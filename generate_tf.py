from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("Gemini_API_KEY")

client=genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
You are an expert Terraform DevOps engineer.

Generate VALID Terraform code only.

Rules:
1. Output ONLY Terraform code
2. No explanations
3. Use AWS provider
4. Use modern Terraform syntax
5. Include all dependencies
6. Include security groups if needed
7. Include networking if needed
8. Make code production ready
"""
def clean_terraform(tf_code):

    tf_code = tf_code.replace("```terraform", "")
    tf_code = tf_code.replace("```", "")

    return tf_code.strip()

def generate_terraform(user_prompt):
    prompt = f"""
                    {SYSTEM_PROMPT}

                    User Request:
                    {user_prompt}

                    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        # model="gemini-2.5-pro",
        contents=prompt
    )

    tf_code = response.text

    cleaned_code = clean_terraform(tf_code)

    return cleaned_code