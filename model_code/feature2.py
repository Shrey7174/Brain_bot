import torch
from torch.utils.data import Dataset, DataLoader
from transformers import BertTokenizer, BertForSequenceClassification

from torch.optim import AdamW

from sklearn.model_selection import train_test_split
import pandas as pd

df = pd.read_csv("combined_features_with_labels.csv")

emotion_responses = {
    0: "normal",
    1: "high_workload",
    2: "low_attention",
    3: "high_attention"
}


df["prompt"] = df["label"].map(emotion_responses)
df["features_str"] = df.drop(columns=["label"]).astype(str).agg(" ".join, axis=1)
df["text_input"] = df["prompt"] + " " + df["features_str"]

X_train, X_test, y_train, y_test = train_test_split(df["text_input"], df["label"], test_size=0.2)

class EmotionChatbotDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_len):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, item):
        text = self.texts[item]
        label = self.labels[item]
        encoding = self.tokenizer.encode_plus(
            text,
            add_special_tokens=True,
            max_length=self.max_len,
            padding="max_length",
            truncation=True,
            return_tensors="pt"
        )
        return {
            "input_ids": encoding["input_ids"].flatten(),
            "attention_mask": encoding["attention_mask"].flatten(),
            "labels": torch.tensor(label, dtype=torch.long)
        }

tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
model = BertForSequenceClassification.from_pretrained("bert-base-uncased", num_labels=4)

train_dataset = EmotionChatbotDataset(X_train.tolist(), y_train.tolist(), tokenizer, max_len=512)
test_dataset = EmotionChatbotDataset(X_test.tolist(), y_test.tolist(), tokenizer, max_len=512)

train_dataloader = DataLoader(train_dataset, batch_size=16, shuffle=True)
test_dataloader = DataLoader(test_dataset, batch_size=16)

optimizer = AdamW(model.parameters(), lr=1e-5)


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

for epoch in range(3):
    model.train()
    for batch in train_dataloader:
        input_ids = batch["input_ids"].to(device)
        attention_mask = batch["attention_mask"].to(device)
        labels = batch["labels"].to(device)

        optimizer.zero_grad()
        outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
        loss = outputs.loss
        loss.backward()
        optimizer.step()

    print(f"Epoch {epoch} - Loss: {loss.item()}")

model.save_pretrained("emotion_chatbot")
tokenizer.save_pretrained("emotion_chatbot")
