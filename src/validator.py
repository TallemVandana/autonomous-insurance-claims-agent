MANDATORY_FIELDS = [
    "policyNumber",
    "policyholderName",
    "incidentDate",
    "location",
    "description",
    "claimType",
    "attachments",
    "initialEstimate"
]

def find_missing_fields(extracted_fields):
    missing = []
    for field in MANDATORY_FIELDS:
        if not extracted_fields.get(field):
            missing.append(field)
    return missing