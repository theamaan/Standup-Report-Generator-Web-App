# Daily Standup Report Generator

Automatically convert daily standup meeting transcripts into structured, actionable reports using Cerebras AI.

## Features

✅ **Transcript Processing** - Paste your standup meeting transcripts  
✅ **Speaker Identification** - Extracts individual speakers and their updates  
✅ **Structured Output** - Organizes information into:
  - Yesterday's work
  - Today's plans  
  - Blockers
  
✅ **Action Items & Summary** - Automatically extracts key takeaways  
✅ **Copy to Clipboard** - Easy report sharing  
✅ **Clean, Professional UI** - Modern web interface  

## Project Structure

```
Project/
├── app.py                   # Flask application & API routes
├── processor.py             # Core transcript processing logic
├── cerebras_client.py       # Cerebras API integration
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (API keys)
├── sample_transcript.txt    # Example standup transcript
├── templates/
│   └── index.html          # Web UI
└── static/
    ├── style.css           # Styling
    └── script.js           # Client-side logic
```

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- Cerebras API key

### 2. Install Dependencies

```bash
cd Project
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Edit `.env` file and add your Cerebras API key:

```env
CEREBRAS_API_KEY=your_actual_api_key_here
```

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### 5. Access the Web Interface

Open your browser and navigate to:
```
http://localhost:5000
```

## Usage

### Option 1: Paste Transcript Directly

1. Go to the web app
2. Paste your standup meeting transcript in the text area
3. Click **"Process Transcript"**
4. Wait for the AI to analyze and generate the report
5. Review the structured report
6. Click **"Copy Report"** to copy to clipboard

### Option 2: Test with Sample Transcript

A sample transcript is provided in `sample_transcript.txt`. Copy its contents and paste into the web app to test the functionality.

## API Endpoints

### `GET /`
Returns the web interface.

### `POST /process`
Processes a standup transcript and returns a structured report.

**Request:**
```json
{
    "transcript": "John: Yesterday I worked on... Today I will..."
}
```

**Response (Success):**
```json
{
    "success": true,
    "data": {
        "speakers": [
            {
                "number": 1,
                "name": "John Smith",
                "yesterday": "Completed authentication module refactoring",
                "today": "Write unit tests for auth module",
                "blockers": "None"
            }
        ],
        "action_items": [
            "Follow up with DevOps on SMTP credentials",
            "Get SSL certificates from IT"
        ],
        "summary": "Team made solid progress on core features. Main blockers are infrastructure access and external dependencies."
    }
}
```

**Response (Error):**
```json
{
    "success": false,
    "error": "Transcript cannot be empty"
}
```

## Configuration

### Cerebras Model
Default model: `qwen-3-235b-a22b-instruct-2507`

To change the model, edit `cerebras_client.py`:
```python
CEREBRAS_MODEL = "your_model_name"
```

### Temperature (AI Creativity)
Default: `0.3` (low = more consistent, structured output)

To adjust, edit `cerebras_client.py`:
```python
"temperature": 0.3,  # Change this value (0.0 - 1.0)
```

### Max Tokens
Default: `2000` tokens per response

To adjust, edit `cerebras_client.py`:
```python
"max_tokens": 2000,  # Change this value
```

## Input Requirements

- **Minimum length**: 20 characters
- **Recommended format**: Speaker names followed by their updates
  ```
  John: Yesterday... Today... Blockers...
  Sarah: Yesterday... Today... Blockers...
  ```
- **Flexible format**: The AI can parse various transcript formats

## Output Format

Each speaker's update includes:
- **Name**: Speaker's name (extracted from transcript)
- **Yesterday**: Work completed in previous day
- **Today**: Planned work for current day
- **Blockers**: Any impediments or dependencies

Global report includes:
- **Action Items**: Key tasks extracted from blockers and commitments
- **Summary**: 2-3 line overview of team progress

## Troubleshooting

### Issue: "CEREBRAS_API_KEY environment variable is not set"
**Solution**: Make sure your `.env` file has the correct API key and is in the project root directory.

### Issue: "API request failed: 401"
**Solution**: Verify your Cerebras API key is valid and has not expired.

### Issue: "Failed to parse Cerebras response as JSON"
**Solution**: This may indicate the API response format changed. Check the API documentation and update `cerebras_client.py` if needed.

### Issue: Flask app won't start
**Solution**: 
- Ensure port 5000 is not in use: `netstat -an | grep 5000`
- Try a different port by editing `app.py`: `app.run(port=5001)`

### Issue: JavaScript console errors
**Solution**: Open browser DevTools (F12) and check the Console tab for specific errors. Ensure all static files loaded correctly (Network tab).

## Limitations

- Maximum request size: 5MB
- API timeout: 30 seconds
- Works best with 2-10 speakers per standup
- Requires pre-transcribed text (no audio processing)

## Future Enhancements

- [ ] Audio file upload with automatic transcription
- [ ] Speaker diarization (identify speakers from audio automatically)
- [ ] PDF/DOCX export
- [ ] Database for storing historical reports
- [ ] Teams/Slack integration
- [ ] Scheduled automatic processing
- [ ] Custom report templates
- [ ] Multi-language support

## License

This project is provided as-is for internal use.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review Cerebras API documentation: https://cerebras.ai/docs
3. Check Flask documentation: https://flask.palletsprojects.com/

## Development Notes

### Key Files Explained

**app.py**
- Flask web server
- Routes for GET `/` (UI) and POST `/process` (API)
- Error handling and response formatting

**processor.py**
- Core business logic
- `parse_transcript()` - validates and cleans input
- `process_transcript()` - orchestrates the full pipeline
- `format_report()` - structures AI response for frontend

**cerebras_client.py**
- Handles all Cerebras API communication
- System prompt design
- Response parsing and error handling

**Frontend (HTML/CSS/JS)**
- Responsive web UI built with vanilla JavaScript
- Client-side form validation
- Real-time report display
- Copy-to-clipboard functionality

### Architecture

```
User Input (Transcript)
        ↓
JavaScript (Client Validation)
        ↓
Flask POST /process Endpoint
        ↓
processor.parse_transcript() - Clean & Validate
        ↓
cerebras_client.process_transcript() - Call Cerebras API
        ↓
processor.format_report() - Structure Response
        ↓
JSON Response
        ↓
JavaScript Display & Formatting
        ↓
User sees formatted Report
```

---

**Version**: 1.0.0  
**Last Updated**: April 2026
