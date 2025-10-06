import os
from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
from pdf2docx import Converter
from docx2pdf import convert

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert_file():
    file = request.files["file"]
    conversion_type = request.form["conversion_type"]

    if not file:
        return "No file uploaded!"

    filename = secure_filename(file.filename)
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)

    try:
        if conversion_type == "pdf_to_word":
            output_path = os.path.join(
                OUTPUT_FOLDER, filename.rsplit(".", 1)[0] + ".docx"
            )
            pdf_to_word(input_path, output_path)

        elif conversion_type == "word_to_pdf":
            output_path = os.path.join(
                OUTPUT_FOLDER, filename.rsplit(".", 1)[0] + ".pdf"
            )
            word_to_pdf(input_path, output_path)

        else:
            return "Invalid conversion type"

    except Exception as e:
        return f"Error during conversion: {str(e)}"

    return send_file(output_path, as_attachment=True)


def pdf_to_word(pdf_path, docx_path):
    """Convert PDF to Word using pdf2docx"""
    cv = Converter(pdf_path)
    cv.convert(docx_path, start=0, end=None)
    cv.close()


def word_to_pdf(docx_path, pdf_path):
    """Convert Word to PDF using docx2pdf"""
    convert(docx_path, pdf_path)


if __name__ == "__main__":
    app.run(debug=True)
