import os
import random
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

# OpenAI latest SDK imports
from openai import OpenAI, OpenAIError

# Optional fallback TTS (gTTS)
try:
    from gtts import gTTS
    HAVE_GTTS = True
except Exception:
    HAVE_GTTS = False

# ---------------------------------------------------------
#  ENV + CLIENT SETUP
# ---------------------------------------------------------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not set")

client = OpenAI(api_key=OPENAI_API_KEY)

resumeFilePath = "backend/uploads/resume.pdf"
jobDescriptionPath = "backend/uploads/job_description.txt"

# ---------------------------------------------------------
#  PDF → TEXT
# ---------------------------------------------------------

import pdfplumber

def pdfToText(filePath):
    text = ""
    with pdfplumber.open(filePath) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text() or ""
            text += extracted + "\n"
    return text

# ---------------------------------------------------------
#  INTERVIEW GENERATION
# ---------------------------------------------------------

def introduction(resumeFilePath, jobDescriptionPath):
    resumeText = pdfToText(resumeFilePath)

    job_desc_text = ""
    if os.path.exists(jobDescriptionPath):
        with open(jobDescriptionPath, "r", encoding="utf-8") as f:
            job_desc_text = f.read()

    prompt = (
        f"You are an interview agent.\n"
        f"Job description:\n{job_desc_text}\n\n"
        f"Candidate resume:\n{resumeText}\n\n"
        "Greet the candidate naturally (use name if found), "
        "and ask the first introductory question tailored to the job description."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an interview agent."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=400
        )
    except OpenAIError as e:
        print("Chat completion error:", e)
        raise

    response_text = response.choices[0].message.content
    print("Interview intro snippet:", response_text)

    generate_audio(response_text, 1)
    return response_text

# ---------------------------------------------------------
#  TEXT → SPEECH (TTS)
# ---------------------------------------------------------

def generate_audio(script, number):
    out_path = Path("static") / f"output{number}.mp3"
    print("Attempting OpenAI TTS...")

    try:
        audio = client.audio.speech.create(
            model="gpt-4o-mini-tts",
            voice="alloy",
            input=script
        )
        audio.stream_to_file(str(out_path))
        print(f"OpenAI TTS saved: {out_path}")
        return

    except OpenAIError as e:
        print("OpenAI TTS failed:", e)

        # gTTS fallback
        if HAVE_GTTS:
            print("Falling back to gTTS...")
            try:
                tts = gTTS(text=script, lang="en")
                tts.save(str(out_path))
                print(f"gTTS fallback saved: {out_path}")
                return
            except Exception as fe:
                print("gTTS also failed:", fe)
                raise

        raise RuntimeError("OpenAI TTS failed and gTTS fallback unavailable.")