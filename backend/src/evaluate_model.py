from evaluate import load

rouge = load("rouge")

def evaluate_summary(prediction, reference):

    results = rouge.compute(
        predictions=[prediction],
        references=[reference]
    )

    return results