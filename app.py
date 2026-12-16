from flask import Flask, render_template, request, jsonify
from gtts import gTTS
from googletrans import Translator
import os
import asyncio

app = Flask(__name__)

# Initialize the translator
translator = Translator()

async def translate_and_save_audio(text, language):
    loop = asyncio.get_event_loop()

    def translate():
        translation = translator.translate(text, dest=language)
        return translation.text

    translated_text = await loop.run_in_executor(None, translate)
    tts = gTTS(text=translated_text, lang=language, slow=False)

    mp3_file = 'static/output.mp3'
    await loop.run_in_executor(None, tts.save, mp3_file)

    return mp3_file

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    if request.method == 'POST':
        text_to_speak = request.json['text_to_speak']
        language = request.json['language']

        mp3_file = asyncio.run(translate_and_save_audio(text_to_speak, language))

        return jsonify({'audio_file': mp3_file})

if __name__ == '__main__':
    app.run(debug=True)
