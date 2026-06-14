from flask import Flask, request
import requests

app = Flask(__name__)

ACCESS_TOKEN = "EAAVIDSZCsgEABRoxQKXBJyyvEM50ZCZCdx0aRltLrQ8bA1KYNn2EZAUpvZCKiYtrrvd1KklD30ltsE74TH4lo7nrJjn4vxTotpcKQUGZBcbliGHKZCK0VH2rZApKSRKgQHYub3EWooDbk9quSc3Eeco4rhdNFxc82f8TKkFXxlS1am68u8ZBYOlHZA9fsSUOHr1z4ehmhESepfRZAEGZClUtWAEZBI6i4fkLNmQw6FgjkxuTrjzeH5bIkhkkg0a0EMYCaWk0O1lZAJRCWfbj8DGwSQCR6VNArZA"
PHONE_NUMBER_ID = "1092574697282750"
VERIFY_TOKEN = "shivshahi123"

def send_message(to, message):
    url = f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": message}
    }
    requests.post(url, headers=headers, json=data)

def get_reply(message):
    msg = message.lower().strip()
    if any(x in msg for x in ["hi", "hello", "helo", "namaskar", "namaste", "hy"]):
        return """🙏 नमस्कार! Shivshahi Paithani मध्ये आपले स्वागत आहे! 🪷

खाली दिलेल्या number टाका आणि आपला प्रश्न निवडा:

1️⃣ Price / किंमत
2️⃣ Delivery किती दिवसात?
3️⃣ COD available आहे का?
4️⃣ Return / Exchange Policy
5️⃣ Quality & Silk proof
6️⃣ Wedding साठी suitable आहे का?
7️⃣ Colour options / New collection
8️⃣ Order confirm proof
9️⃣ Leader registration
🔟 Team शी बोलायचे आहे"""
    elif "1" in msg:
        return "💰 आमच्या Paithani च्या किमती ₹3,000 पासून सुरू होतात.\n\nतुमचा budget किती आहे? त्यानुसार best option दाखवू! 😊"
    elif "2" in msg:
        return "🚚 Delivery 3-7 working days मध्ये होते.\n\nतुमचं location कुठे आहे सांगा!"
    elif "3" in msg:
        return "✅ हो! COD available आहे.\n\nDelivery कुठल्या city साठी आहे?"
    elif "4" in msg:
        return "🔄 Manufacturing defect असल्यास exchange available आहे.\n\nDispatch आधी video पाहून confirm करा! 😊"
    elif "5" in msg:
        return "✨ Premium pure silk आहे! Close-up video आणि proof share करू शकतो.\n\nVideo पाहायचा आहे का?"
    elif "6" in msg:
        return "💍 हो! Wedding साठी perfect choice आहे!\n\nBride साठी आहे का family member साठी?"
    elif "7" in msg:
        return "🎨 Multiple colours available आहेत! Peacock green आणि rani pink most popular!\n\nLatest collection पाहायचे आहे का?"
    elif "8" in msg:
        return "📦 Order confirm झाल्यावर order ID आणि tracking details share करतो.\n\nOrder book करू का?"
    elif "9" in msg:
        return "👩‍💼 Leader बनण्यासाठी:\n1. shivshahipaithani.com वर जा\n2. Register करा\n3. Sponsor ID: fjynt टाका\n\nआणखी माहिती हवी का?"
    elif "10" in msg:
        return "📞 आमची team लवकरच संपर्क करेल!\n\nतुमचं नाव आणि WhatsApp number सांगा! 😊"
    else:
        return """🙏 माफ करा, मला समजलं नाही!

कृपया number टाका:
1️⃣ Price  2️⃣ Delivery  3️⃣ COD
4️⃣ Return  5️⃣ Quality  6️⃣ Wedding
7️⃣ Colours  8️⃣ Order proof
9️⃣ Leader  🔟 Team"""

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Error", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    try:
        entry = data["entry"][0]["changes"][0]["value"]
        message = entry["messages"][0]
        from_number = message["from"]
        msg_text = message["text"]["body"]
        reply = get_reply(msg_text)
        send_message(from_number, reply)
    except:
        pass
    return "OK", 200

if __name__ == "__main__":
    app.run(port=5000)