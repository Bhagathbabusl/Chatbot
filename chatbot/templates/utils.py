import random

responses = {

    # 🏥 Healthcare
    "fever": [
        "Take rest, drink fluids, and consult a doctor if needed.",
        "Monitor your temperature and seek medical advice if it persists."
    ],
    "medicine": [
        "Please consult a doctor before taking medication.",
        "Common medicines include paracetamol, but confirm with a doctor."
    ],
    "doctor_appointment": [
        "You can book a doctor appointment via hospital portal.",
        "Please provide preferred date and time."
    ],
    "health_general": [
        "Maintain a balanced diet, exercise regularly, and sleep well.",
        "Healthy lifestyle includes diet, exercise, and stress control."
    ],

    # 🎓 Education
    "course_info": [
        "We offer courses in AI, Data Science, and Web Development.",
        "Various beginner to advanced courses are available."
    ],
    "fees": [
        "Course fees depend on the program.",
        "You can pay fees in installments."
    ],
    "exam": [
        "Exam schedule will be shared on the portal.",
        "Check dashboard for exam details."
    ],
    "admission": [
        "Apply online through website.",
        "Fill form and upload required documents."
    ],
    "learning": [
        "Start with basics and practice daily.",
        "Python is a good language for beginners."
    ],

    # 🛒 E-commerce
    "product_search": [
        "Here are some products based on your search.",
        "Please specify category for better results."
    ],
    "order_status": [
        "Please provide your order ID.",
        "Track your order using tracking link."
    ],
    "payment": [
        "We accept UPI, debit card, and credit card.",
        "Secure payment options are available."
    ],
    "delivery": [
        "Delivery takes 3–5 business days.",
        "Shipping depends on your location."
    ],
    "refund": [
        "Refunds are processed within 5–7 days.",
        "Contact support for refund help."
    ],
    "cancel_order": [
        "Provide order ID to cancel.",
        "Order can be canceled before shipping."
    ],

    # Common
    "greeting": [
        "Hello! How can I help you?",
        "Hi there!"
    ],
    "goodbye": [
        "Goodbye!",
        "Have a great day!"
    ],
    "contact": [
        "You can contact support via email or phone.",
        "Customer care is available 24/7."
    ]
}

def get_response(intent):
    return random.choice(responses.get(intent, ["Sorry, I didn't understand."]))