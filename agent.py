
import ollama

SERVICES = {
    "government": {
        "name": "Government Services",
        "items": [
            "National Government Services",
            "Online Government Applications",
            "Public Service Information",
            "Government Schemes"
        ]
    },
    "certificate": {
        "name": "Certificate Services",
        "items": [
            "Birth Certificate",
            "Death Certificate",
            "Community Certificate",
            "Income Certificate"
        ]
    },
    "education": {
        "name": "Education Services",
        "items": [
            "School Education",
            "College Education",
            "Scholarships",
            "Online Courses"
        ]
    },
    "utility": {
        "name": "Utility Services",
        "items": [
            "Electricity Services",
            "Water Services",
            "Gas Services",
            "Internet Services"
        ]
    }
}


def help_hub_agent(question):

    q = question.lower().strip()

    if not q:
        return "Please enter your question."


    # CERTIFICATE SERVICES

    if "income" in q:
        return (
            "You need the Income Certificate service. "
            "Go to Certificate Services → Income Certificate."
        )

    elif "birth" in q:
        return (
            "You need the Birth Certificate service. "
            "Go to Certificate Services → Birth Certificate."
        )

    elif "death" in q:
        return (
            "You need the Death Certificate service. "
            "Go to Certificate Services → Death Certificate."
        )

    elif "community" in q:
        return (
            "You need the Community Certificate service. "
            "Go to Certificate Services → Community Certificate."
        )


    # EDUCATION SERVICES

    elif "scholarship" in q:
        return (
            "You need the Scholarships service. "
            "Go to Education Services → Scholarships."
        )

    elif "school" in q:
        return (
            "You need the School Education service. "
            "Go to Education Services → School Education."
        )

    elif "college" in q:
        return (
            "You need the College Education service. "
            "Go to Education Services → College Education."
        )

    elif "course" in q:
        return (
            "You can use the Online Courses service. "
            "Go to Education Services → Online Courses."
        )


    # UTILITY SERVICES

    elif "electricity" in q or "current" in q:
        return (
            "You need Electricity Services. "
            "Go to Utility Services → Electricity Services."
        )

    elif "water" in q:
        return (
            "You need Water Services. "
            "Go to Utility Services → Water Services."
        )

    elif "gas" in q:
        return (
            "You need Gas Services. "
            "Go to Utility Services → Gas Services."
        )

    elif "internet" in q or "wifi" in q:
        return (
            "You need Internet Services. "
            "Go to Utility Services → Internet Services."
        )


    # GOVERNMENT SERVICES

    elif "government" in q or "scheme" in q:
        return (
            "You need Government Services. "
            "Go to Government Services to find the appropriate service."
        )

    elif "public service" in q:
        return (
            "You can find information under "
            "Government Services → Public Services."
        )

    elif "application" in q:
        return (
            "You can explore Online Government Applications "
            "under Government Services."
        )


    # OLLAMA AI RESPONSE

    try:
        response = ollama.chat(
            model="gemma3:1b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are HelpHub AI, an assistant for "
                        "government, certificate, education and "
                        "utility services. Give simple and clear "
                        "answers. Help users find the correct "
                        "service in HelpHub. Do not invent official "
                        "rules, fees or document requirements. "
                        "If you do not know an official detail, "
                        "advise the user to check with the relevant "
                        "government office."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        return response["message"]["content"]

    except Exception:
        return (
            "HelpHub AI is temporarily unavailable. "
            "Please try again later."
        )
