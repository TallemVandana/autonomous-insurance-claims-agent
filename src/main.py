import json
from extractor import read_file, extract_fields
from validator import find_missing_fields
from router import route_claim

file_path = "data/fnol1.txt"

text = read_file(file_path)
fields = extract_fields(text)
missing = find_missing_fields(fields)
route, reason = route_claim(fields, missing)

output = {
    "extractedFields": fields,
    "missingFields": missing,
    "recommendedRoute": route,
    "reasoning": reason
}

print(json.dumps(output, indent=4))