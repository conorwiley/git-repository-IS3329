from flask import Blueprint, jsonify, request

from staff_accounts import get_current_staff
from workflow import build_profile, create_shortlist

api = Blueprint("api", __name__)
PROFILE_FIELDS = ["size", "budget", "width", "surface", "cushioning", "use"]


def clean_profile(raw: dict) -> dict:
    profile = {}
    for field in PROFILE_FIELDS:
        value = raw.get(field)
        profile[field] = None if value in (None, "") else value
    if profile["budget"] is not None:
        profile["budget"] = int(profile["budget"])
    if profile["size"] is not None:
        profile["size"] = str(profile["size"])
    return profile


@api.post("/profiles")
def profiles():
    data = request.get_json(silent=True) or {}
    notes = data.get("notes")
    if not isinstance(notes, str):
        return jsonify({"status": "invalid", "messages": ["'notes' must be text."]}), 400
    return jsonify(build_profile(notes))


@api.post("/recommendations")
def recommendations():
    data = request.get_json(silent=True) or {}
    if not isinstance(data.get("profile"), dict):
        return jsonify({"status": "invalid", "messages": ["'profile' must be an object."]}), 400
    try:
        profile = clean_profile(data["profile"])
    except ValueError:
        return jsonify({"status": "invalid", "messages": ["Budget must be a number."]}), 400

    shop = get_current_staff()["shop"]
    return jsonify(create_shortlist(profile, shop))



@api.app_errorhandler(500)
def server_error(error):
    return jsonify({"status": "server_error",
                    "messages": ["Something went wrong. Nothing was saved. Try again or use manual stock search."]}), 500