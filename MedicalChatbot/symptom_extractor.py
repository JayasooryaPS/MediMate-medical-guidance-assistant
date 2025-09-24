from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

MODEL_NAME = "dmis-lab/biobert-base-cased-v1.1"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForTokenClassification.from_pretrained(MODEL_NAME)
nlp = pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy="simple")

def extract_symptoms(text):
    """
    Returns a list of symptoms or medical entities found in the input text.
    """
    entities = nlp(text)
    symptoms = [e['word'] for e in entities if e['entity_group'] in ["DISEASE", "SYMPTOM"]]
    return list(set(symptoms))
