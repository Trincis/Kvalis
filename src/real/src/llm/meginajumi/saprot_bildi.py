from PIL import Image
import requests
import base64

Image.new("RGB", (512, 512), (220, 30, 30)).save("red.jpg")

with open("red.jpg", "rb") as f:
    img_b = f.read()
    img_64 = base64.b64encode(img_b).decode("ascii")

headers = {
                "Content-Type": "application/json"
                }

zinojums = [
            {
                "role": "system",
                "content":  "what color is the image? answer with one word" #[
                    #{"type": "text", "text": "You are a helpful assistant. You receive an image url, analyze images and provide captions.The captions are concise and factual, as if for a blind person. As much specificity as you can."}
                    #]
            },
            {
                "role": "user",
                "content": f"data:image/jpeg;base64,{img_64}"#[
                    #{"type": "image", "image": att}
                    #]
            }
            ]

payload = {
                "messages": zinojums,
                "max_tokens": 512,
                "temperature": 0.2,
                "top_p": 0.95,
                "top_k": 20
                }

resp = requests.post(
            url="http://127.0.0.1:5000/v1/completions",
            headers=headers,
            json=payload
            )

#atbildes apstrāde
atbilde = resp.json()#['choices'][0]['message']['content']
#atgriež rezultātu
print(str(atbilde))
