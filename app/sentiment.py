# from transformers import pipeline

# sentiment_pipeline = pipeline("sentiment-analysis")

# def get_sentiment(text):
#     return sentiment_pipeline(text)[0]

from transformers import pipeline
from typing import Union

# Use a more nuanced sentiment model (explained below)
sentiment_pipeline = pipeline("sentiment-analysis", model="cardiffnlp/twitter-roberta-base-sentiment")

def get_sentiment(text: Union[str, list]) -> Union[dict, list]:
    """
    Analyzes sentiment of the given text using a fine-tuned sentiment model.
    
    Args:
        text: A string or list of strings to analyze.
        
    Returns:
        A sentiment label and score dictionary or a list of such dictionaries.
    """
    if isinstance(text, str):
        text = text.strip()
        if not text:
            return {"label": "INVALID", "score": 0.0}
        return sentiment_pipeline(text)[0]
    elif isinstance(text, list):
        return sentiment_pipeline([t.strip() for t in text if t.strip()])
    else:
        raise TypeError("Input must be a string or a list of strings.")
