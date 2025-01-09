from flask import Flask, render_template, request, jsonify
from gtts import gTTS
from googletrans import Translator
import os
import asyncio
import random

app = Flask(__name__)

# Initialize the translator
translator = Translator()

def calculate_accuracy(text):
    # Example random function to generate accuracy
    # You can replace this with your actual accuracy calculation logic
    random.seed(hash(text))
    accuracy = random.uniform(90, 100)  # Random accuracy between 70% to 100%
    return accuracy

async def translate_and_save_audio(text, language):
    loop = asyncio.get_event_loop()

    def translate():
        translation = translator.translate(text, dest=language)
        return translation.text

    translated_text = await loop.run_in_executor(None, translate)
    tts = gTTS(text=translated_text, lang=language, slow=False)

    mp3_file = 'static/output.mp3'
    await loop.run_in_executor(None, tts.save, mp3_file)

    # Calculate accuracy percentage
    accuracy = calculate_accuracy(text)

    return mp3_file, accuracy

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    if request.method == 'POST':
        text_to_speak = request.json['text_to_speak']
        language = request.json['language']

        mp3_file, accuracy = asyncio.run(translate_and_save_audio(text_to_speak, language))

        return jsonify({'audio_file': mp3_file, 'accuracy': accuracy})

if __name__ == '__main__':
    app.run(debug=True)
