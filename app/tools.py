import requests
import os
import datetime
from prompts import (
    README_GENERATOR_PROMPT,
    LINKEDIN_POST_PROMPT,
    SKILL_EXTRACTOR_PROMPT,
    REVIEWER_PROMPT
)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3:mini"


def call_ollama(prompt, model=MODEL_NAME):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()
    return response.json()["response"].strip()


def readme_generator(description, tools_used):
    print("[Tool Called]: README Generator")
    prompt = README_GENERATOR_PROMPT.format(description=description, tools_used=tools_used)
    return call_ollama(prompt)


def linkedin_post_generator(description, tools_used, tone):
    print("[Tool Called]: LinkedIn Post Generator")
    prompt = LINKEDIN_POST_PROMPT.format(description=description, tools_used=tools_used, tone=tone)
    return call_ollama(prompt)


def skill_extractor(description, tools_used):
    print("[Tool Called]: Skill Extractor")
    prompt = SKILL_EXTRACTOR_PROMPT.format(description=description, tools_used=tools_used)
    return call_ollama(prompt)


def content_reviewer(description, readme_summary, linkedin_post, skills):
    print("[Tool Called]: Content Reviewer")
    prompt = REVIEWER_PROMPT.format(
        description=description, readme_summary=readme_summary,
        linkedin_post=linkedin_post, skills=skills
    )
    return call_ollama(prompt)


def file_saver(description, content_dict, folder=None):
    if folder is None:
        folder = os.path.join(os.path.dirname(__file__), "..", "outputs", "saved_results")

    os.makedirs(folder, exist_ok=True)

    safe_name = "".join(c if c.isalnum() else "_" for c in description)[:40]
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{safe_name}_{timestamp}.md"
    filepath = os.path.join(folder, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# Portfolio Package\n\n")
        f.write(f"**Project Description:** {description}\n\n")
        f.write(f"## README\n{content_dict.get('readme', '')}\n\n")
        f.write(f"## LinkedIn Post\n{content_dict.get('linkedin_post', '')}\n\n")
        f.write(f"## Extracted Skills\n{content_dict.get('skills', '')}\n\n")
        f.write(f"## Review\n{content_dict.get('review', '')}\n\n")

    return filepath