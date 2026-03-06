from openai import OpenAI

client = OpenAI()

def extract_invoice_ai(text):

    prompt = f"""
Extract the following fields from this invoice text:

vendor
invoice_number
date
amount

Return the result as JSON.

Invoice Text:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content