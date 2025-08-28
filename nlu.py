import spacy
nlp = spacy.load("en_core_web_sm")

def parse_command(text):
    doc = nlp(text.lower())
    if "open" in text and "app" in text:
        return {"action": "open_app"}
    elif "connect" in text and "wifi" in text:
        return {"action": "connect_wifi"}
    elif "write" in text and "file" in text:
        return {"action": "write_file"}
    else:
        return {"action": "unknown"}
