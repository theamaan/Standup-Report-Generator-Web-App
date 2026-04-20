import re
from cerebras_client import CerebrasClient


def parse_transcript(transcript_text):
    """
    Pre-process transcript to identify speakers and clean text.
    
    Args:
        transcript_text (str): Raw transcript text
        
    Returns:
        str: Cleaned transcript
    """
    if not transcript_text or len(transcript_text.strip()) == 0:
        raise ValueError("Transcript cannot be empty")
    
    # Basic cleaning: remove extra whitespace, normalize line endings
    cleaned = "\n".join(line.strip() for line in transcript_text.split("\n") if line.strip())
    
    if len(cleaned) < 20:
        raise ValueError("Transcript is too short to process")
    
    return cleaned


def format_report(cerebras_response):
    """
    Format Cerebras API response into a structured report dictionary.
    
    Args:
        cerebras_response (dict): Response from Cerebras API containing speakers, action items, summary
        
    Returns:
        dict: Formatted report ready for frontend display
    """
    speakers = cerebras_response.get("speakers", [])
    action_items = cerebras_response.get("action_items", [])
    summary = cerebras_response.get("summary", "")
    
    # Format speakers with proper structure
    formatted_speakers = []
    for idx, speaker in enumerate(speakers, 1):
        formatted_speakers.append({
            "number": idx,
            "name": speaker.get("name", "Unknown Speaker"),
            "yesterday": speaker.get("yesterday", "No updates"),
            "today": speaker.get("today", "No plans"),
            "blockers": speaker.get("blockers", "None")
        })
    
    return {
        "speakers": formatted_speakers,
        "action_items": action_items if action_items else [],
        "summary": summary if summary else "No summary available"
    }


def process_transcript(transcript_text):
    """
    Main processing function: clean, send to Cerebras, format response.
    
    Args:
        transcript_text (str): Raw standup meeting transcript
        
    Returns:
        dict: Formatted standup report
        
    Raises:
        ValueError: If transcript is invalid
        Exception: If Cerebras API call fails
    """
    # Step 1: Validate and clean transcript
    cleaned_transcript = parse_transcript(transcript_text)
    
    # Step 2: Call Cerebras API
    client = CerebrasClient()
    cerebras_response = client.process_transcript(cleaned_transcript)
    
    # Step 3: Format for frontend
    formatted_report = format_report(cerebras_response)
    
    return formatted_report
