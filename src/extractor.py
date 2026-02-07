import re
from PyPDF2 import PdfReader

def read_file(file_path):
    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    elif file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

def extract_fields(text):
    fields = {
        "policyNumber": re.search(r"Policy Number:\s*(.*)", text),
        "policyholderName": re.search(r"Policyholder Name:\s*(.*)", text),
        "incidentDate": re.search(r"Incident Date:\s*(.*)", text),
        "incidentTime": re.search(r"Incident Time:\s*(.*)", text),
        "location": re.search(r"Location:\s*(.*)", text),
        "description": re.search(r"Description:\s*(.*)", text),
        "assetType": re.search(r"Asset Type:\s*(.*)", text),
        "assetID": re.search(r"Asset ID:\s*(.*)", text),
        "estimatedDamage": re.search(r"Estimated Damage:\s*(.*)", text),
        "claimType": re.search(r"Claim Type:\s*(.*)", text),
        "attachments": re.search(r"Attachments:\s*(.*)", text),
        "initialEstimate": re.search(r"Initial Estimate:\s*(.*)", text)
    }

    extracted = {}
    for key, match in fields.items():
        extracted[key] = match.group(1).strip() if match else None

    return extracted