import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator
from langdetect import detect_langs, DetectorFactory
import requests
import pyttsx3
import threading

# Ensure consistent detection results
DetectorFactory.seed = 0

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Adjust speech rate

# URL of Rasa Chatbot REST API (Make sure Rasa server is running)
RASA_API_URL = "http://localhost:5005/webhooks/rest/webhook"

# Theme Settings (Medical / Healthcare)
THEME = {
    "bg_main": "#E6F7F8",      # Light Teal background
    "bg_chat": "#FFFFFF",      # White chat area
    "bg_header": "#00838F",    # Deep Teal header
    "fg_header": "#FFFFFF",    # White header text
    "btn_bg": "#0097A7",       # Button Teal
    "btn_fg": "#FFFFFF",       # Button text
    "user_bubble": "#E3F2FD",  # Light Blue for user
    "bot_bubble": "#E0F2F1",   # Light Teal for bot
    "text_user": "#1565C0",    # Darker Blue text for user
    "text_bot": "#00695C"      # Darker Teal text for bot
}

# Create the main chat window
root = tk.Tk()
root.title("MediBot - Your Health Companion 🏥") 
root.geometry("550x700")
root.configure(bg=THEME["bg_main"])

# Header Frame
header_frame = tk.Frame(root, bg=THEME["bg_header"], height=60)
header_frame.pack(fill=tk.X)
header_label = tk.Label(header_frame, text="MediBot Health Assistant", font=("Segoe UI", 16, "bold"), bg=THEME["bg_header"], fg=THEME["fg_header"])
header_label.pack(pady=10)

# Helper function to update chat display safely from any thread
def _display_message(text, tag, prefix_override=None):
    chat_display.config(state=tk.NORMAL)
    
    # Add some spacing
    chat_display.insert(tk.END, "\n")
    
    if prefix_override:
         final_text = f" {prefix_override}: {text} \n"
    else:
        final_text = f" {text} \n"

    # Insert text with specific tag
    msg_index = chat_display.index(tk.END)
    chat_display.insert(tk.END, final_text, tag)
    
    # Configure Tags for "Bubble" look
    # Note: Tkinter Text widget doesn't support rounded bubbles easily, 
    # but we can use background color and margins to simulate it.
    
    # User Style
    chat_display.tag_configure("user", 
        justify="right", 
        foreground=THEME["text_user"], 
        background=THEME["user_bubble"],
        lmargin1=50, lmargin2=50, rmargin=10, # Push to right
        font=("Segoe UI", 11)
    )
    
    # Bot Style
    chat_display.tag_configure("bot", 
        justify="left", 
        foreground=THEME["text_bot"], 
        background=THEME["bot_bubble"],
        lmargin1=10, lmargin2=10, rmargin=50, # Keep to left
        font=("Segoe UI", 11)
    )

    chat_display.config(state=tk.DISABLED)
    chat_display.yview(tk.END)

# Wrapper to construct message 
def display_chat_entry(message_text, role):
    prefix = "You" if role == "user" else "MediBot"
    _display_message(message_text, role, prefix)


# Function to speak bot's response
def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Speech error: {e}")

# Function to send user input to Rasa and display the response
def send_message():
    message = user_input.get().strip()
    if not message:
        return

    # Disable send button during processing
    send_button.config(state=tk.DISABLED, bg="#B0BEC5") # Grey out
    
    # Clear input field immediately
    user_input.delete(0, tk.END)

    def process_thread():
        try:
            # 1. Detect Language (Restricted to English, Hindi, Telugu)
            detected_lang = "en"
            try:
                probs = detect_langs(message)
                print(f"Probabilities: {probs}")
                
                # Check for supported languages
                supported_langs = ['en', 'hi', 'te']
                best_match = None
                
                for res in probs:
                    if res.lang in supported_langs:
                        # Since detect_langs returns sorted list, first match is best match among all
                        # But we want best match among *supported*.
                        # Actually probs is sorted by prob high->low.
                        # So the first one that is in our supported list is the best candidate.
                        detected_lang = res.lang
                        break
                
                print(f"Selected language: {detected_lang}")

            except Exception as e:
                print(f"Language detection failed, defaulting to English: {e}")
                detected_lang = "en"

            # 2. Translate User Message -> English (if needed)
            bot_input_message = message
            display_message_text = message 
            
            if detected_lang != "en":
                 try:
                    # Translate to English for Rasa
                    translator_to_en = GoogleTranslator(source='auto', target='en')
                    bot_input_message = translator_to_en.translate(message)
                 except Exception as trans_e:
                    print(f"Input Translation error: {trans_e}")

            # Display "You: [Original Message]"
            root.after(0, lambda: display_chat_entry(display_message_text, "user"))

            # 3. Send message to Rasa bot
            try:
                response = requests.post(RASA_API_URL, json={
                    "sender": "user", 
                    "message": bot_input_message,
                })
                response.raise_for_status()
                bot_responses = response.json()
            except Exception as req_err:
                err_msg = str(req_err)
                root.after(0, lambda: display_chat_entry(f"Error: {err_msg}", "bot"))
                return

            # 4. Process Bot Responses (English -> Detected Language)
            bot_text_to_speak = ""
            for res in bot_responses:
                original_text = res.get('text', '')
                if original_text:
                    translated_bot_text = original_text
                    if detected_lang != "en":
                        try:
                            translator_to_target = GoogleTranslator(source='auto', target=detected_lang)
                            translated_bot_text = translator_to_target.translate(original_text)
                        except Exception as trans_e:
                            print(f"Bot Response Translation error: {trans_e}")
                    
                    root.after(0, lambda t=translated_bot_text: display_chat_entry(t, "bot"))
                    bot_text_to_speak += translated_bot_text + " "
            
            # 5. Speak bot's response
            if bot_text_to_speak:
                threading.Thread(target=speak, args=(bot_text_to_speak,), daemon=True).start()

        except Exception as e:
            print(f"Error in processing: {e}")
            root.after(0, lambda: display_chat_entry(f"System Error: {e}", "bot"))
        finally:
            # Re-enable send button safely
            root.after(0, lambda: send_button.config(state=tk.NORMAL, bg=THEME["btn_bg"]))

    threading.Thread(target=process_thread, daemon=True).start()

# --- Main UI Setup Continued ---

# Create a frame for the chat area with padding
chat_frame = tk.Frame(root, bg=THEME["bg_main"])
chat_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

# Create a text widget for displaying the chat
chat_display = tk.Text(chat_frame, wrap=tk.WORD, 
                       bg=THEME["bg_chat"], fg="#333333", 
                       font=("Segoe UI", 11), bd=0, padx=10, pady=10)
chat_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
chat_display.config(state=tk.DISABLED)

# Custom Scrollbar
scrollbar = tk.Scrollbar(chat_frame, command=chat_display.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
chat_display.config(yscrollcommand=scrollbar.set)

# Input container
input_frame = tk.Frame(root, bg=THEME["bg_main"])
input_frame.pack(padx=20, pady=(0, 20), fill=tk.X)

# Create an entry field for user input
user_input = tk.Entry(input_frame, font=("Segoe UI", 12), bg="white", fg="black", bd=2, relief=tk.FLAT)
user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 10))

# Create a send button
send_button = tk.Button(input_frame, text="SEND ➤", font=("Segoe UI", 11, "bold"), 
                        bg=THEME["btn_bg"], fg=THEME["btn_fg"], 
                        activebackground="#00B8D4", activeforeground="white",
                        relief=tk.FLAT, command=send_message)
send_button.pack(side=tk.RIGHT, ipady=4, ipadx=10)

# Bind Enter key to send message
root.bind('<Return>', lambda event: send_message())

# Run the GUI application
root.mainloop()
