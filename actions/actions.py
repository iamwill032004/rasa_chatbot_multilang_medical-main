from typing import Any, Text, Dict, List
from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet
from typing import Any, Text, Dict,List
from rasa_sdk import Action, Tracker

class ActionProvideDiseaseInfo(Action):

    def name(self) -> Text:
        return "action_provide_disease_info"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        # Extracting the disease entity from the latest user message
        disease = next(tracker.get_latest_entity_values("disease"), None)

        if not disease:
            dispatcher.utter_message(text="Please specify a disease like diabetes, hypertension, etc.")
            return []

        disease = disease.lower()

        # Map diseases to their responses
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
    "cancer": {
        "symptoms": "varies by type, can include lumps, fatigue, and unexplained weight loss",
        "precautions": "Avoid tobacco, maintain a healthy diet, and undergo regular screenings."
    },
    "stroke": {
        "symptoms": "sudden numbness, confusion, trouble speaking, and vision problems",
        "precautions": "Control high blood pressure, avoid smoking, and manage cholesterol levels."
    },
    "heart disease": {
        "symptoms": "chest pain, shortness of breath, fatigue, and irregular heartbeat",
        "precautions": "Exercise, maintain a healthy diet, monitor blood pressure, and avoid smoking."
    },
    "chronic kidney disease": {
        "symptoms": "fatigue, swollen ankles, frequent urination, and confusion",
        "precautions": "Control blood pressure, avoid NSAIDs, and maintain proper hydration."
    },
    "obesity": {
        "symptoms": "excess body fat, difficulty breathing, joint pain, and decreased mobility",
        "precautions": "Follow a balanced diet, engage in regular physical activity, and seek medical guidance."
    },
    "depression": {
        "symptoms": "persistent sadness, loss of interest, sleep disturbances, and appetite changes",
        "precautions": "Seek professional help, maintain a support network, and consider therapy and exercise."
    },
    "anxiety": {
        "symptoms": "excessive worry, restlessness, rapid heartbeat, and fatigue",
        "precautions": "Practice stress management, seek therapy, and incorporate relaxation techniques."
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

        # Check if the disease is in the data
        if disease in disease_info:
            dispatcher.utter_message(text="symptoms: "+disease_info[disease]["symptoms"])
            dispatcher.utter_message(text="precautions: "+disease_info[disease]["precautions"])
        else:
            dispatcher.utter_message(text="Sorry, I don't have information on that disease. or Please specify a disease like diabetes, hypertension, etc.")

        return []
