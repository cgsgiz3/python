#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 23:27:15 2026

@author: ivan
"""

from google import genai
from google.genai import types



API_KEY = "AQ.Ab8RN6JlpWkp3kwX8rxI7Un-w4meyrQRaT2VD2k-xFdRhnk8Nw"
PROXY_URL = "socks5://43.156.152.110:1080"  # подставьте IP и порт вашего прокси

http_options = types.HttpOptions(
    client_args={"proxy": PROXY_URL},
    async_client_args={"proxy": PROXY_URL},  # если планируете использовать client.aio
)


client = genai.Client(
    api_key=API_KEY,
    http_options=http_options,
)

config = types.GenerateContentConfig(
    system_instruction=(
        "Ты — профессор исторического факультета СПбГУ, эксперт по истории России. "
        "Отвечай строго на русском языке, опирайся на точные исторические факты, даты "
        "и академическую историографию. Соблюдай требуемый формат вывода без лишних слов."
        "Отвечай только ответами из предложенных варинатов, ничего лишнего."
    ),
    temperature=0.1,
)

def GOOGLEget_answer(PROMPT):
    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=PROMPT,
        config=config,
    )
    return response.text

if __name__ == "__main__":
    print(GOOGLEget_answer("Как дела"))