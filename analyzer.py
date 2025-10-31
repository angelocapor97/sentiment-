from transformers import pipeline


class MessageToneAnalyzer:
    def __init__(self, model_name="distilbert-base-uncased-finetuned-sst-2-english"):

        self.analyzer = pipeline(
            "text-classification",
            model=model_name,
            tokenizer=model_name,
            device=0,
        )

    def analyze(self, texts):

        if isinstance(texts, str):
            texts = [texts]

        return self.analyzer(texts)
