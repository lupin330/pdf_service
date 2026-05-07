from flask import Flask, request, jsonify

from utils.pdf_reader import extract_pdf
from processors import inspection, purchase, registration

app = Flask(__name__)

@app.route("/extract", methods=["POST"])
def extract():

    report_type = request.form.get("reportType")
    file = request.files["file"]

    data = extract_pdf(file)

    if report_type == "inspection":
        return jsonify(inspection.process(data))

    elif report_type == "purchase":
        return jsonify(purchase.process(data))

    elif report_type == "registration":
        return jsonify(registration.process(data))

    return jsonify({"error": "Unknown report type"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)