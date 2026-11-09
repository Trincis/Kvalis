"""
Programma izveidota: 09.11.2026

Šeit izmēģinu komunikāciju ar llm/vlm/stt un citu, ko man vajag

Programmas autors: Katrīna Anna Graudiņa
"""
import requests
import json
import base64

with open("bilde.jpg", "rb") as f:
    att=f.read()

att_b64 = base64.b64encode(att).decode()

payload = {"model_name": "Qwen2.5-VL-7B-Instruct-Q4_0.gguf", "args":{"mmproj": "mmproj-F16.gguf"}}
r = requests.post(
        url="http://127.0.0.1:5000/v1/internal/model/load",
        json=payload)

url = "http://127.0.0.1:5000/v1/chat/completions"

headers = {
                "User-Agent": "Mozilla/5.0"
                }

prompt = (
        "<|im_start|>user\n"
        "Can you describe this image?\n"
        "<__media__>\n"
        "<|im_end|>\n"
        "<|im_start|>assistant\n"
        )

zina = [
        {"role": "user", "content": [
            {"type": "text", "text": "can you see the image in url I'm providing you?"},
            {"type": "image_url", "image_url": {"url": "https://static.lsm.lv/media/2026/11/large/1/uish.png"}}
            ]}]

payload = {
        "prompt_string": prompt,
        "multimodal_data":[att_b64]
        }

resp = requests.post(url, json=payload)

print(str(resp.json()))
