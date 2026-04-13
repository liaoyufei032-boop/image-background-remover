"""
Image Background Remover - Flask Backend
"""
import os
import base64
import io
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from rembg import remove
from PIL import Image

app = Flask(__name__)
CORS(app)

@app.route('/remove-bg', methods=['POST'])
def remove_background():
    """Remove background from uploaded image."""
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'Empty filename'}), 400
    
    try:
        img = Image.open(file.stream)
        
        # Remove background
        result = remove(img)
        
        # Convert to PNG bytes
        output = io.BytesIO()
        result.save(output, format='PNG')
        output.seek(0)
        
        # Return as base64 for easy handling on frontend
        img_base64 = base64.b64encode(output.getvalue()).decode('utf-8')
        return jsonify({
            'success': True,
            'image': f'data:image/png;base64,{img_base64}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
