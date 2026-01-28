# app.py
"""
Main entry point for the Pinaka-GPT Flask application.

This file initializes the Flask app, configures the routes, and runs the
server. It's the primary script to execute to start the application.
"""
from flask import Flask, render_template, jsonify, request
from pinaka_gpt.interfaces.controllers.main_controller import MainController



# Initialize Flask app
app = Flask(__name__, template_folder='ui/templates', static_folder='ui/static')

# Initialize the main controller
main_controller = MainController()

@app.route('/')
def index():
    """
    Renders the main user interface.
    """
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    API endpoint for the Small LLM Chat feature.
    """
    data = request.get_json()
    response = main_controller.handle_chat(data)
    return jsonify(response)

@app.route('/api/summarize', methods=['POST'])
def summarize():
    """
    API endpoint for the Text Summarization feature.
    """
    data = request.get_json()
    response = main_controller.handle_summarize(data)
    return jsonify(response)

@app.route('/api/summarize-file', methods=['POST'])
def summarize_file():
    """
    API endpoint for the File Summarization feature.
    """
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    if file:
        response = main_controller.handle_file_summarize(file)
        return jsonify(response)

@app.route('/api/translate', methods=['POST'])
def translate():
    """
    API endpoint for the Translation feature.
    """
    data = request.get_json()
    response = main_controller.handle_translate(data)
    return jsonify(response)

@app.route('/api/ocr-summarize', methods=['POST'])
def ocr_summarize():
    """
    API endpoint for the Image to Text Summary feature.
    """
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    if file:
        response = main_controller.handle_ocr_summarize(file)
        return jsonify(response)

@app.route('/api/explain-code', methods=['POST'])
def explain_code():
    """
    API endpoint for the Code Explainer feature.
    """
    data = request.get_json()
    response = main_controller.handle_explain_code(data)
    return jsonify(response)

@app.route('/api/rag-query', methods=['POST'])
def rag_query():
    """
    API endpoint for the RAG feature.
    """
    if 'files' not in request.files:
        return jsonify({"error": "No files part"}), 400
    files = request.files.getlist('files')
    if not files or files[0].filename == '':
        return jsonify({"error": "No selected files"}), 400
    
    query = request.form.get('query')
    if not query:
        return jsonify({"error": "No query provided"}), 400

    response = main_controller.handle_rag_query(files, query)
    return jsonify(response)

