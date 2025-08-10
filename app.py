
from flask import Flask, request, jsonify
import os
import psycopg2

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin")

# Connect to PostgreSQL
def get_db_connection():
    conn = psycopg2.connect(DATABASE_URL)
    return conn

@app.route("/")
def home():
    return "Betting Code Converter is running!"

@app.route("/convert", methods=["POST"])
def convert_code():
    data = request.json
    code = data.get("code")
    # Example: conversion logic placeholder
    converted_code = code[::-1]  # Just reverse for demo
    return jsonify({"converted_code": converted_code})

@app.route("/admin", methods=["GET"])
def admin_panel():
    password = request.args.get("password")
    if password != ADMIN_PASSWORD:
        return jsonify({"error": "Unauthorized"}), 403
    return jsonify({"message": "Welcome to Admin Panel!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
