def route_claim(fields, missing_fields):
    description = (fields.get("description") or "").lower()
    estimated_damage = fields.get("estimatedDamage")

    if missing_fields:
        return "Manual Review", "Mandatory fields are missing."

    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        return "Investigation Flag", "Suspicious keywords found in description."

    if fields.get("claimType", "").lower() == "injury":
        return "Specialist Queue", "Injury-related claim requires specialist handling."

    if estimated_damage and int(estimated_damage) < 25000:
        return "Fast-track", "Estimated damage is below ₹25,000."

    return "Standard Processing", "Default claim processing route."