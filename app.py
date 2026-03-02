#!/usr/bin/env python3
from flask import Flask, render_template, request, send_file, jsonify
import pikepdf
import os
import string
import itertools

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({'error': 'No file'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file'}), 400
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)
    return jsonify({'success': True, 'filename': file.filename})

@app.route('/bruteforce', methods=['POST'])
def bruteforce():
    data = request.json
    filename = data.get('filename')
    max_len = int(data.get('max_length', 6))
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    
    def try_pwd(pwd):
        try:
            with pikepdf.open(input_path, password=pwd) as pdf:
                output_path = os.path.join(UPLOAD_FOLDER, f"decrypted_{filename}")
                pdf.save(output_path)
                return True
        except:
            return False
    
    attempts = 0
    
    if try_pwd(''):
        return jsonify({'success': True, 'password': '(empty)', 'attempts': 1, 'download': f'/download/decrypted_{filename}'})
    attempts += 1
    
    for length in range(1, min(max_len+1, 8)):
        for combo in itertools.product(string.digits, repeat=length):
            pwd = ''.join(combo)
            attempts += 1
            if try_pwd(pwd):
                return jsonify({'success': True, 'password': pwd, 'attempts': attempts, 'download': f'/download/decrypted_{filename}'})
    
    for length in range(1, min(max_len+1, 5)):
        for combo in itertools.product(string.ascii_lowercase, repeat=length):
            pwd = ''.join(combo)
            attempts += 1
            if try_pwd(pwd):
                return jsonify({'success': True, 'password': pwd, 'attempts': attempts, 'download': f'/download/decrypted_{filename}'})
    
    return jsonify({'success': False, 'attempts': attempts})

@app.route('/manual', methods=['POST'])
def manual():
    data = request.json
    filename = data.get('filename')
    password = data.get('password')
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    
    try:
        with pikepdf.open(input_path, password=password) as pdf:
            output_path = os.path.join(UPLOAD_FOLDER, f"decrypted_{filename}")
            pdf.save(output_path)
            return jsonify({'success': True, 'download': f'/download/decrypted_{filename}'})
    except:
        return jsonify({'success': False, 'error': 'Incorrect password'})

@app.route('/download/<filename>')
def download(filename):
    return send_file(os.path.join(UPLOAD_FOLDER, filename), as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
