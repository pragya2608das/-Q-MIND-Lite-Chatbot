def detect_emotion(text):

    text = text.lower()

    if any(word in text for word in [
        "happy", "great", "good", "excited",
        "awesome", "wonderful"
    ]):
        return "Happy"

    elif any(word in text for word in [
        "sad", "depressed", "cry",
        "upset", "lonely"
    ]):
        return "Sad"

    elif any(word in text for word in [
        "worried", "anxious",
        "nervous", "fear",
        "stress", "stressed"
    ]):
        return "Anxious"

    elif any(word in text for word in [
        "angry", "mad",
        "hate", "frustrated"
    ]):
        return "Angry"

    return "Neutral"