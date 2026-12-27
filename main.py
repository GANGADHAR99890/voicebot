def analyze_intent(text):
    """
    A simple rule-based intent analyzer.
    """
    text_lower = text.lower()
    if "account" in text_lower:
        if "balance" in text_lower:
            return "account_balance"
        return "account_query"
    elif "faq" in text_lower or "question" in text_lower:
        return "faq_query"
    else:
        return "general_query"

def generate_response(intent, user_text):
    """
    Returns a pre-defined response based on the detected intent.
    """
    responses = {
        "account_query": "I can help with your account information. Try asking about the sample account balance.",
        "account_balance": "The demo account balance is $1,234.56.",
        "faq_query": "This demo answers questions about a sample account. Try typing account balance.",
        "general_query": "I'm not sure I understand. Could you please clarify your question?"
    }
    return responses.get(intent, "I'm sorry, I didn't understand that.")

if __name__ == "__main__":
    print("Customer support demo. Type a question or exit.")
    while True:
        try:
            question = input("> ").strip()
        except EOFError:
            break
        if question.lower() == "exit":
            break
        print(generate_response(analyze_intent(question), question))
