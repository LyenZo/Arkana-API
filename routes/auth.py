from flask import Blueprint, request, jsonify
from auth.cognito_service import create_cognito_user
from models.User import User
from extentions import db

auth_bpc = Blueprint ("cognito_auth", __name__)

@auth_bpc.route("/register", methods=["POST"])
def register():
    """
    Registrar usuario en Cognito
    ---
    tags:
        -Cognito
    consumes:
        -application/json
    parameters:
        -in: body
            name: body
            required: true
            schema:
    
    """