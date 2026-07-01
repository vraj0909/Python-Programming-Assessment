def basic_chatbot():
    print("Chatbot: Hello! I am a simple rule-based chatbot.")
    print("Chatbot: You can say things like 'hello', 'how are you', or 'bye'.")
    print("Chatbot: Type 'bye' to exit the chat.\n")
    
    while True:
        # Get user input, strip whitespace, and convert to lowercase for easy matching
        user_input = input("You: ").strip().lower()
        
        # Rule-based logic using if-elif statements
        if user_input in ["hello", "hi", "hey", "greetings"]:
            print("Chatbot: Hi there! How can I help you today?")
            
        elif user_input == "how are you" or user_input == "how are you?":
            print("Chatbot: I'm just a Python script, but I'm functioning perfectly. Thanks for asking!")
            
        elif user_input in ["what is your name", "what is your name?"]:
            print("Chatbot: I am PyBot, your friendly neighborhood assistant.")
            
        elif user_input == "bye" or user_input == "goodbye":
            print("Chatbot: Goodbye! Have a great day!")
            break # Exit the loop to end the chat
            
        elif user_input == "":
            print("Chatbot: You didn't say anything! I'm still here.")
            
        else:
            print("Chatbot: I'm sorry, I don't understand that. Try saying 'hello' or 'how are you'.")

# Run the chatbot
if __name__ == "__main__":
    basic_chatbot()