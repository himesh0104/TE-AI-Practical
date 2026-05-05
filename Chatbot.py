def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hii" in user_input:
        return "hello welcome to our service, How can I help you"
    elif "price" in user_input or "cost" in user_input:
        return "Our prices vary depending on the product, check our website"
    elif "hours" in user_input or "time" in user_input:
        return "We are open from 9AM to 9PM, Monday to Saturday"
    elif "location" in user_input or "where" in user_input:
        return "we are located in the city center, vist our anytime!!"
    elif "order" in user_input:
        return "you can place an order through our website or app"
    else:
        return "Sorry i didnt understand that can you please rephrase??"

print("Customer Support Chatbot (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower()=="exit":
        print("Bot: Goodbye!!")
        break
    response = chatbot_response(user_input)
    print("Bot: ",response)