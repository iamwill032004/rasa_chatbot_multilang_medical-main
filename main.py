# import tkinter as tk
# import asyncio
# from rasa.core.agent import Agent
# from tkinter import scrolledtext

# # Load Rasa model
# try:
#     agent = Agent.load('models')  # Ensure you have a trained model in 'models/'
#     print("✅ Rasa model loaded successfully!")
# except Exception as e:
#     print("❌ Error loading model:", e)
#     agent = None  # Handle missing model scenario

# # Function to handle user input
# def handle_user_input(event=None):
#     user_message = entry_box.get()
#     if user_message.strip():
#         chat_area.config(state=tk.NORMAL)
#         chat_area.insert(tk.END, "You: " + user_message + '\n')
#         chat_area.config(state=tk.DISABLED)
#         entry_box.delete(0, tk.END)

#         # Get bot response
#         if agent:
#             responses = asyncio.run(agent.handle_text(user_message))  # Await coroutine
#             if responses:  
#                 bot_reply = responses[0]['text']
#             else:
#                 bot_reply = "I'm not sure how to respond to that."
#         else:
#             bot_reply = "Chatbot is not available. Please check your Rasa model."

#         # Display bot response
#         chat_area.config(state=tk.NORMAL)
#         chat_area.insert(tk.END, "Bot: " + bot_reply + '\n')
#         chat_area.config(state=tk.DISABLED)
#         chat_area.yview(tk.END)

# # Tkinter window setup
# root = tk.Tk()
# root.title("Medical Chatbot")

# # Chat area
# chat_area = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD, height=20, width=50)
# chat_area.grid(row=0, column=0, columnspan=2)

# # User input box
# entry_box = tk.Entry(root, width=40)
# entry_box.grid(row=1, column=0)

# # Send button
# send_button = tk.Button(root, text="Send", width=10, command=handle_user_input)
# send_button.grid(row=1, column=1)

# # Bind Enter key to send button
# root.bind('<Return>', handle_user_input)

# # Run the Tkinter main loop
# root.mainloop()



import tkinter as tk
import requests
import pyttsx3
import threading

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Adjust speech rate

# URL of Rasa Chatbot REST API (Make sure Rasa server is running)
RASA_API_URL = "http://localhost:5005/webhooks/rest/webhook"

# Create the main chat window
root = tk.Tk()
root.title("Health Chatbot 🤖")
root.geometry("500x600")
root.configure(bg="#F0F0F0")  # Background color

# Create a frame for the chat area
chat_frame = tk.Frame(root, bg="#F0F0F0")
chat_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Create a text widget for displaying the chat
chat_display = tk.Text(chat_frame, wrap=tk.WORD, bg="#FFFFFF", fg="black", font=("Arial", 12))
chat_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_display.config(state=tk.DISABLED)  # Make it read-only

# Create a scrollbar for the chat display
scrollbar = tk.Scrollbar(chat_frame, command=chat_display.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
chat_display.config(yscrollcommand=scrollbar.set)

# Create an entry field for user input
user_input = tk.Entry(root, font=("Arial", 14), bg="#E8E8E8", fg="black")
user_input.pack(padx=10, pady=5, fill=tk.X)

# Create a send button
send_button = tk.Button(root, text="Send", font=("Arial", 14), bg="#4CAF50", fg="white", command=lambda: threading.Thread(target=send_message).start())
send_button.pack(padx=10, pady=5, fill=tk.X)

# Function to speak bot's response
def speak(text):
    engine.say(text)
    engine.runAndWait()
    send_button.config(state=tk.NORMAL)  # Re-enable send button after speech is done

# Function to send user input to Rasa and display the response
def send_message():
    message = user_input.get().strip()
    if message:
        # Disable send button during processing
        send_button.config(state=tk.DISABLED)
        
        # Display user message (Right aligned)
        chat_display.config(state=tk.NORMAL)
        chat_display.insert(tk.END, f"\nYou: {message}\n", "user")
        chat_display.tag_configure("user", justify="right", foreground="blue")
        chat_display.config(state=tk.DISABLED)
        
        user_input.delete(0, tk.END)  # Clear input field

        # Send message to Rasa bot
        response = requests.post(RASA_API_URL, json={"sender": "user", "message": message})
        bot_responses = response.json()
        
        bot_text = ""
        chat_display.config(state=tk.NORMAL)
        for res in bot_responses:
            chat_display.insert(tk.END, f"\nBot: {res['text']}\n", "bot")
            bot_text += res['text'] + " "
        chat_display.tag_configure("bot", justify="left", foreground="green")
        chat_display.config(state=tk.DISABLED)
        chat_display.yview(tk.END)  # Scroll to the bottom

        # Speak bot's response
        threading.Thread(target=speak, args=(bot_text,)).start()

# Run the GUI application
root.mainloop()
