from flask import Flask, request

from twilio.twiml.messaging_response import MessagingResponse

from twilio.rest import Client

from ai.processor import process_message

from generator.builder import build_website

from deployment.vercel import deploy_site

from dotenv import load_dotenv

import threading

import os

import requests

from voice import transcribe_audio

load_dotenv()

app = Flask(__name__)


def generate_website(message, sender):

    try:

        print("\nMESSAGE RECEIVED:")
        print(message)

        ai_data = process_message(
            message
        )

        print("\nAI DATA:")
        print(ai_data)

        website_path = build_website(
            ai_data
        )

        print("\nWEBSITE GENERATED:")
        print(website_path)

        live_url = deploy_site(
            website_path
        )

        print("\nLIVE URL:")
        print(live_url)

        client = Client(
            os.getenv(
                "TWILIO_ACCOUNT_SID"
            ),
            os.getenv(
                "TWILIO_AUTH_TOKEN"
            )
        )

        client.messages.create(
            body=f"""
✅ Website Generated Successfully

🌐 {live_url}
""",
            from_="whatsapp:+14155238886",
            to=sender
        )

    except Exception as e:

        print("\nERROR:")
        print(str(e))


@app.route('/')
def home():

    return "AI Website Generator Running"

@app.route('/webhook', methods=['POST'])
def webhook():

    incoming_msg = request.values.get(
        'Body',
        ''
    )

    sender = request.values.get(
        'From',
        ''
    )

    num_media = int(
        request.values.get(
            'NumMedia',
            0
        )
    )

    if num_media > 0:

        media_type = request.values.get(
            'MediaContentType0',
            ''
        )

        if "audio" in media_type:

            media_url = request.values.get(
                'MediaUrl0'
            )

            print("\nVOICE MESSAGE RECEIVED")

            response = requests.get(
                media_url,
                auth=(
                    os.getenv(
                        "TWILIO_ACCOUNT_SID"
                    ),
                    os.getenv(
                        "TWILIO_AUTH_TOKEN"
                    )
                )
            )

            with open(
                "voice.ogg",
                "wb"
            ) as f:

                f.write(
                    response.content
                )

            print("\nVOICE FILE SAVED")

            incoming_msg = transcribe_audio(
                "voice.ogg"
            )

            print("\nTRANSCRIBED TEXT:")
            print(incoming_msg)

            if not incoming_msg.strip():

                response = MessagingResponse()

                response.message(
                    "❌ Could not understand voice message"
                )

                return str(response)

    thread = threading.Thread(
        target=generate_website,
        args=(incoming_msg, sender)
    )

    thread.start()

    response = MessagingResponse()

    response.message(
        "✅ Website generation started..."
    )

    return str(response)


if __name__ == "__main__":

    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )