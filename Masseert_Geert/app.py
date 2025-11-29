import os
from flask import Flask, request, jsonify, render_template, send_from_directory
from datetime import date
import sys
import importlib.util

# Add the current directory to the Python path to import ankle_whisperer
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the ankle_whisperer functionality
ankle_whisperer_spec = importlib.util.spec_from_file_location("ankle_whisperer", "ankle_whisperer.py")
ankle_whisperer = importlib.util.module_from_spec(ankle_whisperer_spec)
ankle_whisperer_spec.loader.exec_module(ankle_whisperer)

app = Flask(__name__)

# Global variable to store log entries (in production, you'd use a persistent database)
log_entries = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/prescribe', methods=['POST'])
def prescribe():
    try:
        data = request.json
        pain_level = data.get('pain_level', 'moderate')
        swelling_level = data.get('swelling_level', 'mild')
        days_since_injury = int(data.get('days_since_injury', 1))
        
        # Generate prescription using the updated ankle_whisperer logic
        prescription = ankle_whisperer.generate_prescription(
            pain_level=pain_level,
            swelling_level=swelling_level,
            days_since_injury=days_since_injury
        )
        
        return jsonify(prescription)
    except Exception as e:
        return jsonify({
            'title': 'Error',
            'phase_description': f'An error occurred: {str(e)}',
            'prescription': ['Please try again.'],
            'gif_url': 'https://media.giphy.com/media/3o7TKsQ8UQ1h2nQj4E/giphy.gif'
        }), 500

@app.route('/log', methods=['POST'])
def log():
    try:
        data = request.json
        log_entry = ankle_whisperer.MassageLogEntry(
            date=date.today(),
            duration_minutes=data.get('duration_minutes', 0),
            status_input=data.get('status_input', ''),
            prescription_used=data.get('prescription_used', ''),
            geert_rating=data.get('geert_rating', 0),
            notes=data.get('notes', '')
        )

        log_entries.append(log_entry)

        # Check for unlocked badges
        badges_result = ankle_whisperer.check_for_badges(log_entries)

        return jsonify({
            'status': 'success',
            'message': 'Log entry added successfully',
            'new_badges': badges_result['badges'],
            'badge_gifs': badges_result['gif_urls']
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'An error occurred: {str(e)}'
        }), 500

# Static file routes for manifest and icons
@app.route('/manifest.json')
def serve_manifest():
    return send_from_directory('.', 'manifest.json', mimetype='application/manifest+json')

@app.route('/favicon-16x16.png')
@app.route('/favicon-32x32.png')
@app.route('/apple-touch-icon.png')
@app.route('/icon-192.png')
@app.route('/icon-192-maskable.png')
@app.route('/icon-512.png')
@app.route('/icon-512-maskable.png')
def serve_favicon():
    import os
    # Get the filename from the URL path
    filename = os.path.basename(request.path)
    return send_from_directory('.', filename)

if __name__ == '__main__':
    # Create the templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)