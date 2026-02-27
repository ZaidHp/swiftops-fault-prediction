import os
import google.generativeai as genai

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyB0NAND52UshIFXFmRrcgg8nfPwe1xXAAY")
genai.configure(api_key=GEMINI_API_KEY)

def generate_incident_report(log_texts: list) -> str:
    """
    Sends the anomalous log sequence to the LLM to generate a DevOps triage report.
    Automatically detects the best available model for the provided API key.
    """
    if not log_texts:
        return "No log data provided for analysis."

    formatted_logs = "\n".join([f"{i+1}. {log}" for i, log in enumerate(log_texts)])
    print(f"Formatted Logs for LLM:\n{formatted_logs}\n")
    
    prompt = f"""
    You are 'SwiftOps', an expert DevOps AI Assistant. 
    An anomaly prediction model has just flagged a potential system fault based on the following sequence of system logs. The last log in the sequence is the one that triggered the anomaly alert.
    
    Log Sequence leading to the anomaly:
    {formatted_logs}
    
    Provide a brief, professional incident triage report. Include:
    1. A suspected root cause based on the sequence.
    2. The immediate impact of the final anomalous log.
    3. One recommended troubleshooting step for the engineering team.
    
    Keep it under 4 sentences. Be direct and technical.
    """
    
    try:
        valid_model_name = None
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                valid_model_name = m.name
                if 'flash' in m.name:
                    break
        
        if not valid_model_name:
            return "LLM Generation Failed: No text-generation models are accessible with this API key."

        model = genai.GenerativeModel(valid_model_name)
        response = model.generate_content(prompt)
        return response.text.strip()
        
    except Exception as e:
        return f"LLM Generation Failed: {str(e)}. Please review the raw logs manually."