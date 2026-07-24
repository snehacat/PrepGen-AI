from flask import Flask, render_template, request, jsonify, send_file
import os
import time
from prompt_engine import PromptEngine
from pdf_reader import PDFReader
from feedback import FeedbackManager
from dotenv import load_dotenv
import json

load_dotenv()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure required directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

prompt_engine = PromptEngine()
pdf_reader = PDFReader()
feedback_manager = FeedbackManager()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_questions():
    try:
        # Get form data
        input_type = request.form.get('input_type')
        question_type = request.form.get('question_type')
        difficulty = request.form.get('difficulty')
        num_questions = request.form.get('num_questions')
        custom_instructions = request.form.get('custom_instructions', '')
        regenerate = request.form.get('regenerate') == 'true'
        
        # Get content based on input type
        content = ""
        if input_type == 'topic':
            content = request.form.get('topic_text')
        elif input_type == 'text':
            content = request.form.get('manual_text')
        elif input_type == 'pdf':
            if 'pdf_file' not in request.files:
                return jsonify({'error': 'No PDF file uploaded'}), 400
            
            file = request.files['pdf_file']
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            # Save and read PDF
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            content = pdf_reader.extract_text(filepath)
            
            if not content:
                return jsonify({'error': 'Could not extract text from PDF'}), 400
        
        if not content:
            return jsonify({'error': 'No content provided'}), 400
        
        # Generate questions using AI and measure latency
        start_time = time.time()
        result_data = prompt_engine.generate_questions(
            content=content,
            question_type=question_type,
            difficulty=difficulty,
            num_questions=int(num_questions),
            custom_instructions=custom_instructions,
            regenerate=regenerate
        )
        
        if 'error' in result_data:
            return jsonify({'error': result_data['error']}), 500
        
        generation_time = round(time.time() - start_time, 2)
        
        # Save to output file
        output_file = os.path.join(app.config['OUTPUT_FOLDER'], 'generated_questions.txt')
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(result_data['questions'])
        
        return jsonify({
            'success': True,
            'questions': result_data['questions'],
            'prompt': result_data['prompt'],
            'prompt_analysis': result_data['analysis'],
            'prompt_structure': result_data['structure'],
            'prompt_score': result_data['score'],
            'prompt_components': result_data['components'],
            'generation_time': generation_time,
            'input_source': input_type.capitalize(),
            'output_file': 'generated_questions.txt'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/feedback', methods=['POST'])
def submit_feedback():
    try:
        data = request.get_json()
        question_type = data.get('question_type')
        difficulty = data.get('difficulty')
        rating = data.get('rating')
        accurate = data.get('accurate')
        helpful = data.get('helpful')
        needs_improvement = data.get('needs_improvement')
        
        feedback_manager.save_feedback(
            question_type=question_type, 
            difficulty=difficulty, 
            rating=rating, 
            accurate=accurate, 
            helpful=helpful, 
            needs_improvement=needs_improvement
        )
        
        return jsonify({'success': True, 'message': 'Feedback saved successfully'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download')
def download_output():
    try:
        output_file = os.path.join(app.config['OUTPUT_FOLDER'], 'generated_questions.txt')
        if os.path.exists(output_file):
            return send_file(output_file, as_attachment=True)
        else:
            return jsonify({'error': 'No output file found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
