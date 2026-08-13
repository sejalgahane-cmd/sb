def predict_priority(text):

    text = text.lower()

    high = [
        "fire",
        "danger",
        "accident",
        "emergency"
    ]

    medium = [
        "broken",
        "urgent",
        "problem",
        "not working"
    ]

    if any(word in text for word in high):
        return "HIGH"

    if any(word in text for word in medium):
        return "MEDIUM"

    return "LOW"