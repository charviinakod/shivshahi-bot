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

WELCOME_MSG = """🙏 नमस्कार! Shivshahi Paithani मध्ये आपले स्वागत आहे! 🪷

खाली दिलेल्या number टाका:

1️⃣ Price किती आहे?
2️⃣ Quality कशी आहे?
3️⃣ Pure silk आहे का?
4️⃣ Handmade आहे का?
5️⃣ COD available आहे का?
6️⃣ Home delivery मिळेल का?
7️⃣ Delivery किती दिवसात?
8️⃣ Parcel वेळेत येईल का?
9️⃣ Order proof मिळेल का?
🔟 Colour same येईल ना?
1️⃣1️⃣ Photo सारखीच येईल का?
1️⃣2️⃣ Video मिळेल का?
1️⃣3️⃣ Colour fade होणार नाही?
1️⃣4️⃣ घरी clean करता येईल का?
1️⃣5️⃣ Return / Exchange होईल का?
1️⃣6️⃣ Return policy काय आहे?
1️⃣7️⃣ Courier charges आहेत का?
1️⃣8️⃣ Discount मिळेल का?
1️⃣9️⃣ Bulk order discount आहे का?
2️⃣0️⃣ First-time buyer साठी special?
2️⃣1️⃣ अजून colour options आहेत का?
2️⃣2️⃣ Paithani चा type काय आहे?
2️⃣3️⃣ Wedding साठी suitable आहे का?
2️⃣4️⃣ Best-selling Paithani कोणती?
2️⃣5️⃣ Best-selling colour कोणता?
2️⃣6️⃣ Budget मध्ये best option?
2️⃣7️⃣ कमी दरात original मिळेल का?
2️⃣8️⃣ Custom design होईल का?
2️⃣9️⃣ Blouse stitching मिळेल का?
3️⃣0️⃣ Frock stitching होईल का?
3️⃣1️⃣ Gift packing मिळेल का?
3️⃣2️⃣ नवीन collection कधी येणार?
3️⃣3️⃣ आज नवीन design आलेत का?
3️⃣4️⃣ बाहेर स्वस्त का?
3️⃣5️⃣ Same saree दुसरीकडे स्वस्त का?
3️⃣6️⃣ Sample पाहायला मिळेल का?
3️⃣7️⃣ Bulk minimum quantity किती?

*फक्त number type करा!* 😊"""

REPLIES = {
    "1": "💰 ह्या Paithani ची price ₹1,000 पासून ₹2,00,000 पर्यंत आहे 😊 Pure silk quality आहे.\n\n👉 तुमचा budget किती आहे? त्यात best option दाखवू का?",
    "2": "✨ Premium silk, rich zari आणि neat finishing आहे 👍\n\n👉 Wedding साठी आहे का normal function साठी?",
    "3": "🪷 हो, pure silk आहे! Close-up video आणि proof share करू शकतो.\n\n👉 Video पाहून confirm कराल का?",
    "4": "🤝 ही handloom / semi-handloom type आहे.\n\n👉 Handmade heavy look पाहिजे का light weight option?",
    "5": "✅ हो, COD available आहे!\n\n👉 Delivery कुठल्या city साठी आहे?",
    "6": "🚚 हो, All India home delivery आहे!\n\n👉 Urgent आहे का? Date सांगा म्हणजे timeline confirm करतो.",
    "7": "📦 3–7 working days मध्ये delivery होते.\n\n👉 Exact location सांगा म्हणजे accurate estimate देतो.",
    "8": "✅ हो, tracking ID देतो आणि proper follow-up घेतो.\n\n👉 Function date कधी आहे?",
    "9": "📋 हो, order ID आणि tracking details share करतो.\n\n👉 Order book करू का तुमच्या नावावर?",
    "10": "🎨 हो, 90–95% same येतो. Lighting मुळे slight difference असू शकतो.\n\n👉 तुम्हाला exact हाच shade हवा आहे ना?",
    "11": "📸 हो, exact same product dispatch करतो.\n\n👉 Dispatch आधी live video पाहायचा आहे का?",
    "12": "🎥 हो, full details video share करतो.\n\n👉 Close-up border आणि pallu पण दाखवू का?",
    "13": "💎 Proper care घेतल्यास colour fade होत नाही.\n\n👉 First wash dry clean चालेल ना?",
    "14": "👗 First wash dry clean recommended आहे.\n\n👉 Regular use साठी घेत आहात का special occasion साठी?",
    "15": "🔄 Manufacturing defect असल्यास exchange available आहे.\n\n👉 Dispatch आधी confirm करून घ्याल का?",
    "16": "📜 Policy clear आहे - unused condition मध्ये support देतो.\n\n👉 Tension नको, आधी video पाहून final करा 😊",
    "17": "🚚 Location नुसार courier charges लागू होतात.\n\n👉 City सांगा म्हणजे exact charges सांगतो.",
    "18": "😊 Best possible price देतो!\n\n👉 Single piece आहे की multiple घ्यायचेत?",
    "19": "🎁 हो, quantity वर special rate देतो.\n\n👉 किती pieces पाहिजेत?",
    "20": "🌟 हो, proper guidance आणि best value suggestion देतो.\n\n👉 First time घेत आहात का Paithani?",
    "21": "🎨 हो, multiple colours available आहेत!\n\n👉 Bright colour पाहिजे की pastel?",
    "22": "🪷 ही Paithani type आहे.\n\n👉 Similar design आणखी पाहायचे आहेत का?",
    "23": "💍 हो, wedding साठी perfect choice आहे!\n\n👉 Bride साठी आहे का family member साठी?",
    "24": "🏆 Rani pink आणि green सध्या जास्त demand मध्ये आहेत!\n\n👉 Trendy colour पाहिजे की traditional?",
    "25": "🌸 Peacock green आणि rani pink most selling आहेत!\n\n👉 तुम्हाला कोणता shade जास्त आवडतो?",
    "26": "💰 Budget range मध्ये elegant options available आहेत.\n\n👉 Budget exact सांगा म्हणजे best suggest करतो.",
    "27": "✅ Quality नुसार price ठरतो, budget range मध्ये options दाखवू शकतो.\n\n👉 Budget किती consider करत आहात?",
    "28": "🎨 Limited customisation available आहे.\n\n👉 Colour change हवा आहे का border pattern?",
    "29": "👗 Blouse piece included आहे, stitching arrange करू शकतो.\n\n👉 Size ready आहे का measurement द्याल?",
    "30": "✂️ हो, stitching possible आहे!\n\n👉 Design reference आहे का?",
    "31": "🎁 हो, premium gift packing available आहे!\n\n👉 Direct gift address ला पाठवायचं आहे का?",
    "32": "✨ नवीन collection regularly येते!\n\n👉 Latest arrivals पाहायचे आहेत का?",
    "33": "🆕 हो, नवीन designs available आहेत!\n\n👉 Heavy bridal दाखवू का lightweight?",
    "34": "💎 Quality, silk weight आणि zari मध्ये फरक असतो.\n\n👉 Original pure silk priority आहे का budget option?",
    "35": "🔍 Photo same असतो पण material quality वेगळी असते.\n\n👉 Compare करून difference दाखवू का?",
    "36": "📹 Video आणि close-up details share करू शकतो.\n\n👉 कोणत्या colour चा sample पाहिजे?",
    "37": "📦 Requirement नुसार discuss करू शकतो.\n\n👉 Wholesale साठी घेत आहात का function साठी?",
}

def get_reply(message):
    msg = message.strip()
    
    # Check for greetings
    greetings = ["hi", "hello", "helo", "namaskar", "namaste", "hy", "hii", "hey", "नमस्कार", "नमस्ते", "हॅलो"]
    if any(g in msg.lower() for g in greetings):
        return WELCOME_MSG
    
    # Check for number replies 1-37
    if msg in REPLIES:
        return REPLIES[msg]
    
    # Default fallback
    return """🙏 माफ करा, मला समजलं नाही!

कृपया फक्त number टाका (1-37) 😊

किंवा *Hi* टाका menu पाहण्यासाठी!"""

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
