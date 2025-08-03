from llama_cpp import Llama

llm = Llama.from_pretrained(
    repo_id="harshroxnox/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF",
    filename="mistral-7b-instruct-v0.3-q5_k_m.gguf",
)

def generate_response(user_text):
    prompt = f"""
You are an emotionally intelligent, supportive, and cognitively aware assistant.
Respond to the user's message in a thoughtful, human-like way, helping them with empathy and insight.

User Message: "{user_text}"

Response:
"""

    response = llm.create_chat_completion(
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response["choices"][0]["message"]["content"]

print("Cognitive Chatbot is running. Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break
    response = generate_response(user_input)
    print("Chatbot:", response)
