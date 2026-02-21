def validate_input(data):
    required_fields = ["gender", "season", "occasion"]
    for field in required_fields:
        if field not in data:
            return False, f"Missing field: {field}"
    return True, "Valid input"


def format_response(recommendations, generated_outfit):
    return {
        "recommended_items": recommendations,
        "ai_generated_style": generated_outfit
    }