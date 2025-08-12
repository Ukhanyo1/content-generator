import os
from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv
import openai
from PIL import Image
import uuid

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/generated"

def generate_text(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": f"Write a short description about: {prompt}"}]
    )
    return response.choices[0].message.content.strip()

def generate_code(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": f"Write a code snippet for: {prompt}"}]
    )
    return response.choices[0].message.content.strip()

def generate_image(prompt):
    response = openai.Image.create(
        prompt=f"Illustration for: {prompt}",
        n=1,
        size="512x512"
    )
    image_url = response['data'][0]['url']
    return image_url

@app.route("/generate", methods=["POST"])
def generate():
    prompt = request.form.get("prompt")
    image_file = request.files.get("image")

    text = generate_text(prompt)
    code = generate_code(prompt)
    image_url = generate_image(prompt)

    with open(os.path.join(app.config["UPLOAD_FOLDER"], "text.txt"), "w") as f:
        f.write(text)

    with open(os.path.join(app.config["UPLOAD_FOLDER"], "code.py"), "w") as f:
        f.write(code)

    return jsonify({
        "text": text,
        "code": code,
        "image_url": image_url
    })

@app.route("/download/<filetype>")
def download(filetype):
    filename_map = {
        "text": "text.txt",
        "code": "code.py",
        "image": "image.png"
    }
    filename = filename_map.get(filetype)
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
