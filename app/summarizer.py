from transformers import pipeline 
#transformers is a library by hugging face 
#pipeline is an api for tasks like summarization, classification, translations, etc

summarizer=pipeline("summarization",model="facebook/bart-large-cnn")
#initialize summarization pipeline using pretrained model
 
def summarize_text(text):
    if len(text.split())<50:
            return "Please enter at least 50 words"
    summary=summarizer(text, max_length=130,min_length=30,do_sample=False)
    return summary[0]['summary_text']