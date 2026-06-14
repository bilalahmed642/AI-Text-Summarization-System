from transformers import (
    BartTokenizer,
    BartForConditionalGeneration,
    Trainer,
    TrainingArguments
)

from datasets import Dataset


def train_model():

    # Sample training data
    data = {
        "document": [
            "Artificial Intelligence is changing healthcare.",
            "Machine learning improves recommendation systems."
        ],
        "summary": [
            "AI transforms healthcare.",
            "ML improves recommendations."
        ]
    }

    dataset = Dataset.from_dict(data)

    # Load tokenizer and model
    tokenizer = BartTokenizer.from_pretrained(
        "facebook/bart-large-cnn"
    )

    model = BartForConditionalGeneration.from_pretrained(
        "facebook/bart-large-cnn"
    )

    # Tokenization function
    def tokenize_function(example):

        inputs = tokenizer(
            example["document"],
            max_length=128,
            truncation=True,
            padding="max_length"
        )

        targets = tokenizer(
            example["summary"],
            max_length=32,
            truncation=True,
            padding="max_length"
        )

        inputs["labels"] = targets["input_ids"]

        return inputs

    tokenized_dataset = dataset.map(tokenize_function)

    # Training arguments
    training_args = TrainingArguments(
        output_dir="./models/saved_model",
        per_device_train_batch_size=2,
        num_train_epochs=1,
        learning_rate=2e-5,
        save_steps=10,
        logging_steps=10
    )

    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset
    )

    # Train model
    trainer.train()

    # Save model
    model.save_pretrained("./models/saved_model")

    print("Model training complete and saved.")