from transformers import BertForSequenceClassification, Trainer

def train_model(train_data):
    model = BertForSequenceClassification.from_pretrained("bert-base-uncased")
    trainer = Trainer(model=model, train_dataset=train_data)
    trainer.train()
