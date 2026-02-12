import json

def load_faqs():
    with open("faq_data.json", "r") as file:
        return json.load(file)

def get_response(user_query, faqs):
    user_query = user_query.lower()

    for category in faqs:
        for keyword in faqs[category]["keywords"]:
            if keyword in user_query:
                return faqs[category]["answer"]

    return "Sorry 😔 I couldn’t find an answer. Please contact the college office."
