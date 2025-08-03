import torch
from transformers import BertTokenizer, BertForSequenceClassification
from llama_cpp import Llama

# Load BERT-based emotion-aware chatbot model
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = BertForSequenceClassification.from_pretrained("emotion_chatbot")
tokenizer = BertTokenizer.from_pretrained("emotion_chatbot")
model.to(device)
model.eval()

# Load Mistral LLM using llama-cpp
llm = Llama.from_pretrained(
    repo_id="harshroxnox/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF",
    filename="mistral-7b-instruct-v0.3-q5_k_m.gguf",
)

emotion_responses = {
    0: "You're doing fine. Let's continue.",
    1: "It seems you're under a high workload. Consider a break?",
    2: "Your attention seems low. Want to refocus?",
    3: "You're highly attentive — great job!"
}

def generate_input_text(user_text):
    fake_eeg_vector = " ".join(["0.1"] * 128)
    return f"{user_text} {fake_eeg_vector}"

def generate_emotion_response(user_text):
    text_input = generate_input_text(user_text)
    encoding = tokenizer.encode_plus(
        text_input,
        add_special_tokens=True,
        max_length=512,
        padding="max_length",
        truncation=True,
        return_tensors="pt"
    )

    input_ids = encoding["input_ids"].to(device)
    attention_mask = encoding["attention_mask"].to(device)

    with torch.no_grad():
        outputs = model(input_ids=input_ids, attention_mask=attention_mask)
        predicted_label = torch.argmax(outputs.logits, dim=1).item()

    return emotion_responses[predicted_label]

def refine_with_mistral(response_text):
    prompt = f"""
You are a compassionate and cognitively aware assistant.
Improve the following chatbot response to sound more natural, warm, and human-like, while preserving its intended cognitive message and guidance.

Original: "{response_text}"

Improved Response:
"""
    refined_output = llm.create_chat_completion(
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return refined_output["choices"][0]["message"]["content"]

# Chatbot loop
print("Neurolinguistic Chatbot is running. Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break
    raw_response = generate_emotion_response(user_input)
    improved_response = refine_with_mistral(raw_response)
    print("Chatbot:", improved_response)
    print("Chatbot: Tell me more or ask a question.")