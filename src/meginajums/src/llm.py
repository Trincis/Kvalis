"""
Programma izveidota: 09.11.2026

Šeit izmēģinu komunikāciju ar llm/vlm/stt un citu, ko man vajag

Pēdējās izmaiņas: 11.11.2026 - atklājās, ka problēma bija ar media tagu. dabūju, ka redz :)

Programmas autors: Katrīna Anna Graudiņa
"""
import requests
import json
import base64

#atver attēlu lasīšanai pa baitiem un ielasa to kā mainīgo att
with open("test3.jpg", "rb") as f:
    att=f.read()
#iekodē attēla baitus base64
att_b64 = base64.b64encode(att).decode()

#ielādē vajadzīgo modeli. Ja ir izkomentēts, tad jau ir ielādēts
payload = {"model": "Qwen2.5-VL-7B-Instruct-Q4_0.gguf", "args":{"mmproj": "mmproj-F16.gguf"}}
r = requests.post(
        url="http://127.0.0.1:5000/v1/internal/model/load",
        json=payload)


markierim = "http://127.0.0.1:5005/props"
url = "http://127.0.0.1:5005/completions"
markieris = requests.get(markierim).json()["media_marker"]
#I guess lai varētu ar gudro internetu apspriesties
headers = {
                "User-Agent": "Mozilla/5.0"
                }

prompt = (
        "<|im_start|>user\n"
        "Can you describe this image?\n"
        "Image is provided in base64 encoding\n"
        f"{markieris}\n"
        "<|im_end|>\n"
        "<|im_start|>assistant\n"
        )

zina = [
        {"role": "user", "content": [
            {"type": "text", "text": "can you see the image in url I'm providing you?"},
            {"type": "image_url", "image_url": {"url": "https://static.lsm.lv/media/2026/11/large/1/uish.png"}}
            ]}]

payload = {
        "prompt":{
            "prompt_string": prompt,
            "multimodal_data":[att_b64]
        }
        }

resp = requests.post(url, json=payload)

print(resp.status_code)

#open("test.jpg", "wb").write(base64.b64decode(resp.json()["choices"][0]["text"]))
atb = json.loads(resp.text)
print(str(atb))
#print(str(atb["content"]))
