from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

class ActionPredictDisease(Action):
    def name(self) -> Text:
        return "action_predict_disease"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        # Get all the symptom entities from the conversation
        symptoms = []
        for event in tracker.events:
            if event.get("event") == "user" and event.get("parse_data"):
                for entity in event.get("parse_data", {}).get("entities", []):
                    if entity.get("entity") == "symptom":
                        symptom = entity.get("value").lower()
                        if symptom not in symptoms:
                            symptoms.append(symptom)
        
        # If no symptoms are provided, ask for symptoms
        if not symptoms:
            dispatcher.utter_message(text="I need to know your symptoms to predict a possible disease. Could you please tell me what symptoms you're experiencing?")
            return []
        
        # Simple symptom-to-disease mapping for prediction
        symptom_disease_map = {
            # Diabetes symptoms
            "increased thirst": "diabetes",
            "frequent urination": "diabetes",
            "extreme hunger": "diabetes",
            "unexplained weight loss": "diabetes",
            "fatigue": "diabetes",
            "blurred vision": "diabetes",
            
            # Hypertension symptoms
            "headaches": "hypertension",
            "shortness of breath": "hypertension",
            "nosebleeds": "hypertension",
            "dizziness": "hypertension",
            "chest pain": "hypertension",
            
            # Asthma symptoms
            "wheezing": "asthma",
            "chest tightness": "asthma",
            "coughing": "asthma",
            "trouble breathing": "asthma",
            
            # Pneumonia symptoms
            "cough with phlegm": "pneumonia",
            "fever": "pneumonia",
            "chills": "pneumonia",
            "difficulty breathing": "pneumonia",
            
            # COVID-19 symptoms
            "loss of taste": "covid-19",
            "loss of smell": "covid-19",
            "sore throat": "covid-19",
            "dry cough": "covid-19",
            
            # Tuberculosis symptoms
            "coughing up blood": "tuberculosis",
            "night sweats": "tuberculosis",
            "weight loss": "tuberculosis",
            
            # Malaria symptoms
            "sweating": "malaria",
            "muscle aches": "malaria",
            "chills and fever": "malaria",
            
            # Dengue symptoms
            "severe headache": "dengue",
            "pain behind eyes": "dengue",
            "joint pain": "dengue",
            "high fever": "dengue",
            
            # Influenza symptoms
            "body aches": "influenza",
            "runny nose": "influenza",
            
            # Arthritis symptoms
            "joint stiffness": "arthritis",
            "joint swelling": "arthritis",
            "decreased range of motion": "arthritis",
            
            # Heart disease symptoms
            "irregular heartbeat": "heart disease",
            "chest discomfort": "heart disease",
            
            # Chronic kidney disease symptoms
            "swollen ankles": "chronic kidney disease",
            "persistent itching": "chronic kidney disease",
            
            # Migraine symptoms
            "sensitivity to light": "migraine",
            "sensitivity to sound": "migraine",
            "nausea": "migraine",
            "vomiting": "migraine",
            
            # Epilepsy symptoms
            "temporary confusion": "epilepsy",
            "uncontrollable jerking movements": "epilepsy",
            "loss of consciousness": "epilepsy",
            
            # Alzheimer's symptoms
            "memory loss": "alzheimer's",
            "confusion": "alzheimer's",
            "difficulty completing familiar tasks": "alzheimer's"
        }
        
        # Count disease occurrences based on symptoms
        disease_counts = {}
        matched_symptoms = []
        
        for symptom in symptoms:
            for key_symptom, disease in symptom_disease_map.items():
                if symptom in key_symptom or key_symptom in symptom:
                    matched_symptoms.append(key_symptom)
                    if disease in disease_counts:
                        disease_counts[disease] += 1
                    else:
                        disease_counts[disease] = 1
        
        # If no diseases match the symptoms
        if not disease_counts:
            dispatcher.utter_message(text="I couldn't determine a specific disease based on the symptoms you provided. Please consult a healthcare professional for a proper diagnosis.")
            return []
        
        # Find the disease with the highest count
        predicted_disease = max(disease_counts, key=disease_counts.get)
        confidence = disease_counts[predicted_disease] / len(symptoms)
        
        # Get disease information
        disease_info = {
            "diabetes": {
                "symptoms": "increased thirst, frequent urination, hunger, fatigue, and blurred vision",
                "precautions": "Maintain a balanced diet, exercise regularly, and monitor blood sugar levels."
            },
            "hypertension": {
                "symptoms": "headaches, dizziness, shortness of breath, and nosebleeds",
                "precautions": "Reduce salt intake, manage stress, and exercise regularly."
            },
            "asthma": {
                "symptoms": "shortness of breath, chest tightness, coughing, and wheezing",
                "precautions": "Avoid triggers, use prescribed inhalers, and monitor air quality."
            },
            "pneumonia": {
                "symptoms": "cough with phlegm, fever, chills, and difficulty breathing",
                "precautions": "Get vaccinated, maintain proper hygiene, and seek prompt medical care."
            },
            "covid-19": {
                "symptoms": "fever, cough, loss of taste/smell, fatigue, and breathing difficulties",
                "precautions": "Wear masks, practice social distancing, get vaccinated, and maintain hand hygiene."
            },
            "tuberculosis": {
                "symptoms": "persistent cough, chest pain, coughing up blood, and weight loss",
                "precautions": "Complete the full course of antibiotics, maintain nutrition, and avoid crowded places."
            },
            "malaria": {
                "symptoms": "fever, chills, sweating, headache, and muscle aches",
                "precautions": "Use mosquito nets, apply insect repellent, and take antimalarial medication when traveling."
            },
            "dengue": {
                "symptoms": "high fever, severe headache, pain behind the eyes, and joint pain",
                "precautions": "Prevent mosquito bites, eliminate standing water, and use mosquito repellent."
            },
            "influenza": {
                "symptoms": "fever, cough, sore throat, body aches, and fatigue",
                "precautions": "Get the seasonal flu vaccine, wash hands regularly, and avoid close contact with sick people."
            },
            "arthritis": {
                "symptoms": "joint pain, stiffness, swelling, and decreased range of motion",
                "precautions": "Maintain a healthy weight, exercise, and consider physical therapy."
            },
            "heart disease": {
                "symptoms": "chest pain, shortness of breath, fatigue, and irregular heartbeat",
                "precautions": "Exercise, maintain a healthy diet, monitor blood pressure, and avoid smoking."
            },
            "chronic kidney disease": {
                "symptoms": "fatigue, swollen ankles, frequent urination, and confusion",
                "precautions": "Control blood pressure, avoid NSAIDs, and maintain proper hydration."
            },
            "migraine": {
                "symptoms": "severe headache, sensitivity to light and sound, and nausea",
                "precautions": "Avoid known triggers, maintain a regular sleep schedule, and use medication as prescribed."
            },
            "epilepsy": {
                "symptoms": "recurrent seizures, temporary confusion, and loss of awareness",
                "precautions": "Take prescribed medication, avoid seizure triggers, and maintain a regular sleep schedule."
            },
            "alzheimer's": {
                "symptoms": "memory loss, confusion, and difficulty completing familiar tasks",
                "precautions": "Engage in cognitive exercises, maintain a healthy lifestyle, and have regular medical check-ups."
            }
        }
        
        # Prepare response
        response = f"Based on the symptoms you've described ({', '.join(matched_symptoms)}), "
        response += f"I think you might have {predicted_disease}.\n\n"
        
        if predicted_disease in disease_info:
            response += f"Common symptoms of {predicted_disease} include: {disease_info[predicted_disease]['symptoms']}\n\n"
            response += f"Precautions: {disease_info[predicted_disease]['precautions']}\n\n"
        
        response += "Please note that this is not a professional medical diagnosis. "
        response += "If you're concerned about your health, please consult a healthcare professional."
        
        dispatcher.utter_message(text=response)
        
        # Set the predicted disease as a slot
        return [SlotSet("predicted_disease", predicted_disease)]