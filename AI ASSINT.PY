
import google.generativeai as genai


API_KEY = "AIzaSyD6y5Eq5b6I1zFEoG9fZfhV2b6Gds_g2Dc"
genai.configure(api_key=API_KEY)


messages = []

model = genai.GenerativeModel("gemini-1.5-flash")

def completion(message):
    global messages
    messages.append({
        "role": "user",
        "content": [message]
    })

    
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(message)

    reply = response.text    
    
    messages.append({
        "role": "assistant",
        "content": [reply]
    })

    print(f"Jarvis: {reply}")

if __name__ == "__main__":
    print("Jarvis: Hello! How can I assist you today?\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Jarvis: Goodbye!")
            break
        completion(user_input)
