from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

model_name = "sshleifer/distilbart-cnn-12-6"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

summarizer = pipeline(
    "summarization",
    model=model,
    tokenizer=tokenizer
)

def generate_summary(text):

    inputs = tokenizer(
        text,
        truncation=True,
        max_length=900,
        return_tensors=None
    )

    safe_text = tokenizer.decode(
        tokenizer(text, truncation=True, max_length=900)["input_ids"],
        skip_special_tokens=True
    )

    result = summarizer(
        safe_text,
        max_length=300,
        min_length=30,
        do_sample=False
    )

    return result[0]["summary_text"]