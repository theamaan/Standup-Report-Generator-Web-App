from flask import Flask, render_template, request, jsonify
from processor import process_transcript
import traceback

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max request size


@app.route('/')
def index():
    """Serve the main application page."""
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process():
    """
    API endpoint to process standup transcript.
    
    Expected JSON:
    {
        "transcript": "raw transcript text"
    }
    
    Returns JSON:
    {
        "success": bool,
        "data": {...report data...},
        "error": "error message if any"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'transcript' not in data:
            return jsonify({
                "success": False,
                "error": "Missing 'transcript' field in request"
            }), 400
        
        transcript_text = data['transcript'].strip()
        
        if not transcript_text:
            return jsonify({
                "success": False,
                "error": "Transcript cannot be empty"
            }), 400
        
        # Process the transcript
        report = process_transcript(transcript_text)
        
        return jsonify({
            "success": True,
            "data": report
        }), 200
        
    except ValueError as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400
    except Exception as e:
        error_msg = f"Error processing transcript: {str(e)}"
        print(f"[ERROR] {error_msg}")
        print(traceback.format_exc())
        return jsonify({
            "success": False,
            "error": error_msg
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy"}), 200


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
