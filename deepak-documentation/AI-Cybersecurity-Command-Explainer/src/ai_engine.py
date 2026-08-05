"""
ai_engine.py

Handles communication with the Gemini AI model to generate
cybersecurity command explanations.
"""
import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def explain_command(command):

    prompt = f"""
You are an experienced SOC Analyst and Cybersecurity Engineer.

Analyze the following cybersecurity command:

{command}

Return ONLY valid JSON.

Do NOT return Markdown.
Do NOT use code fences.
Do NOT include explanations outside JSON.

If the command is incomplete, explain what is missing.

If flags are present, explain what each flag does.

If targets, filenames, hostnames, IP addresses, or domains are present,
briefly explain their role in the command.

Return this exact JSON structure:

{{
    "description":"",
    "syntax":"",
    "expected_output":"",
    "security_implications":"",
    "mitre": {{
        "tactic":"",
        "technique":""
    }},
    "defensive_guidance":[
        ""
    ],
    "best_practices":[
        ""
    ]
}}

Requirements:

- Explain the purpose of the command.
- Explain every flag used.
- Explain the target if present.
- Describe what the command is trying to accomplish.
- Explain expected terminal output.
- Mention possible security risks.
- Map to the most appropriate MITRE ATT&CK tactic and technique.
- Provide defensive recommendations.
- Provide security best practices.
- Keep responses concise and technically accurate.
"""
    try:

        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )

        text = response.text.strip()
        return json.loads(text)
    except Exception as e:

        return {
            "description": "Gemini AI unavailable.",
            "syntax": "",
            "expected_output": "",
            "security_implications": str(e),
            "mitre": {
                "tactic": "",
                "technique": ""
            },
            "defensive_guidance": [],
            "best_practices": []
        }