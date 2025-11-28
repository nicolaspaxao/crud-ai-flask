import os

import openai

openai.api_key = os.getenv("OPENAI_API_KEY")


def extract_text_from_pdf(path):
    # use PyPDF2 for quick extraction
    from PyPDF2 import PdfReader

    reader = PdfReader(path)
    texts = []
    for page in reader.pages:
        texts.append(page.extract_text())
    return "\n".join([p for p in texts if p])


def generate_summary_from_file(path):
    text = extract_text_from_pdf(path)
    prompt = (
        f"Resuma o texto a seguir em português, tópicos e 5 bullets:\n\n{text[:15000]}"
    )

    resp = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=512,
    )

    return resp.choices[0].message.content
