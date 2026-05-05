def chatbot_response(user_input):
    user_input = user_input.lower()

    responses = {
        ("hello", "hi", "hey"): "Hello! Welcome to our customer support service. How can I help you?",
        ("price", "cost", "charges"): "Prices depend on the product. Please share the product name for details.",
        ("hours", "time", "open"): "We are open from 9 AM to 9 PM, Monday to Saturday.",
        ("location", "where", "address"): "Our store is located in the city center.",
        ("order", "booking", "buy"): "You can place an order through our website or mobile app.",
        ("return", "refund", "replace"): "Returns and replacements are accepted within 7 days of delivery.",
        ("delivery", "shipping"): "Standard delivery usually takes 3 to 5 working days.",
    }

    for keywords, response in responses.items():
        if any(keyword in user_input for keyword in keywords):
            return response

    return "Sorry, I did not understand that. Can you please rephrase?"


if __name__ == "__main__":
    print("Customer Support Chatbot (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break

        print("Bot:", chatbot_response(user_input))
