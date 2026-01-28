from flask import Flask, request, jsonify
import os
from extractor.parse import extract_form16_data

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_file():
    if "pdf" not in request.files:
        return jsonify({"error": "No PDF uploaded"}), 400

    pdf = request.files["pdf"]
    filepath = os.path.join(UPLOAD_FOLDER, pdf.filename)
    pdf.save(filepath)
    
    try:
        data = extract_form16_data(filepath)
        return jsonify({"status": "success", "data": data})

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
