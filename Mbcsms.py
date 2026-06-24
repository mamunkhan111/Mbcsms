import requests
import re
import time
import json
from datetime import datetime

# ============================================================
#  
# ============================================================
API_TOKEN = "g7sCo9lCyruDJYG1gRlYCEK6u780q3ecOTpzawpEY0s"
BOT_TOKEN = "8618305528:AAF64PwFIlsw091Hbns8fGQqvwVSW6_4iCY"
CHAT_ID = "-1001153782407"

NUMBER_BOT = "https://t.me/Updateotpnew_bot"
MAIN_CHANNEL = "https://t.me/updaterange"

# ============================================================
#   
# ============================================================
SERVICE_NAMES = {
    "whatsapp": "WA",
    "telegram": "TG",
    "facebook": "FB",
    "messenger": "MSG",
    "imessage": "IM",
    "signal": "SG",
    "viber": "VB",
    "line": "LN",
    "wechat": "WC",
    "instagram": "IG",
    "twitter": "TW",
    "tiktok": "TK",
    "snapchat": "SC",
    "linkedin": "LI",
    "youtube": "YT",
    "reddit": "RD",
    "bank": "BNK",
    "bKash": "BK",
    "nagad": "NG",
    "rocket": "RK",
    "paypal": "PP",
    "stripe": "ST",
    "google pay": "GP",
    "apple pay": "AP",
    "google": "GO",
    "amazon": "AM",
    "apple": "AP",
    "microsoft": "MS",
    "uber": "UB",
    "airbnb": "AB",
    "spotify": "SP",
    "netflix": "NF",
}

def get_service_short_name(sender):
    if not sender:
        return "OTP"
    sender_lower = sender.lower()
    for key, short in SERVICE_NAMES.items():
        if key in sender_lower:
            return short
    if len(sender) <= 3:
        return sender.upper()
    return f"{sender[:2]}{sender[-1]}".upper()

# ============================================================
#    -  + 
# ============================================================
COUNTRY_DATA = {
    "880": {"flag": "", "name": "Bangladesh"},
    "91": {"flag": "", "name": "India"},
    "92": {"flag": "", "name": "Pakistan"},
    "94": {"flag": "", "name": "Sri Lanka"},
    "977": {"flag": "", "name": "Nepal"},
    "93": {"flag": "", "name": "Afghanistan"},
    "95": {"flag": "", "name": "Myanmar"},
    "856": {"flag": "", "name": "Laos"},
    "855": {"flag": "", "name": "Cambodia"},
    "84": {"flag": "", "name": "Vietnam"},
    "60": {"flag": "", "name": "Malaysia"},
    "65": {"flag": "", "name": "Singapore"},
    "62": {"flag": "", "name": "Indonesia"},
    "63": {"flag": "", "name": "Philippines"},
    "66": {"flag": "", "name": "Thailand"},
    "1": {"flag": "", "name": "USA"},
    "44": {"flag": "", "name": "UK"},
    "61": {"flag": "", "name": "Australia"},
    "81": {"flag": "", "name": "Japan"},
    "82": {"flag": "", "name": "South Korea"},
    "86": {"flag": "", "name": "China"},
    "49": {"flag": "", "name": "Germany"},
    "33": {"flag": "", "name": "France"},
    "39": {"flag": "", "name": "Italy"},
    "34": {"flag": "", "name": "Spain"},
    "7": {"flag": "", "name": "Russia"},
    "55": {"flag": "", "name": "Brazil"},
    "52": {"flag": "", "name": "Mexico"},
    "966": {"flag": "", "name": "Saudi Arabia"},
    "971": {"flag": "", "name": "UAE"},
    "965": {"flag": "", "name": "Kuwait"},
    "20": {"flag": "", "name": "Egypt"},
    "27": {"flag": "", "name": "South Africa"},
    "234": {"flag": "", "name": "Nigeria"},
    "254": {"flag": "", "name": "Kenya"},
    "229": {"flag": "", "name": "Benin"},
    "223": {"flag": "", "name": "Mali"},
    "225": {"flag": "", "name": "Ivory Coast"},
    "226": {"flag": "", "name": "Burkina Faso"},
    "227": {"flag": "", "name": "Niger"},
    "228": {"flag": "", "name": "Togo"},
    "231": {"flag": "", "name": "Liberia"},
    "232": {"flag": "", "name": "Sierra Leone"},
    "233": {"flag": "", "name": "Ghana"},
    "235": {"flag": "", "name": "Chad"},
    "236": {"flag": "", "name": "Central African Republic"},
    "237": {"flag": "", "name": "Cameroon"},
    "238": {"flag": "", "name": "Cape Verde"},
    "239": {"flag": "", "name": "Sao Tome"},
    "240": {"flag": "", "name": "Equatorial Guinea"},
    "241": {"flag": "", "name": "Gabon"},
    "242": {"flag": "", "name": "Congo"},
    "243": {"flag": "", "name": "DR Congo"},
    "244": {"flag": "", "name": "Angola"},
    "245": {"flag": "", "name": "Guinea-Bissau"},
    "248": {"flag": "", "name": "Seychelles"},
    "249": {"flag": "", "name": "Sudan"},
    "250": {"flag": "", "name": "Rwanda"},
    "251": {"flag": "", "name": "Ethiopia"},
    "252": {"flag": "", "name": "Somalia"},
    "253": {"flag": "", "name": "Djibouti"},
    "255": {"flag": "", "name": "Tanzania"},
    "256": {"flag": "", "name": "Uganda"},
    "257": {"flag": "", "name": "Burundi"},
    "258": {"flag": "", "name": "Mozambique"},
    "260": {"flag": "", "name": "Zambia"},
    "261": {"flag": "", "name": "Madagascar"},
    "262": {"flag": "", "name": "Reunion"},
    "263": {"flag": "", "name": "Zimbabwe"},
    "264": {"flag": "", "name": "Namibia"},
    "265": {"flag": "", "name": "Malawi"},
    "266": {"flag": "", "name": "Lesotho"},
    "267": {"flag": "", "name": "Botswana"},
    "268": {"flag": "", "name": "Eswatini"},
    "269": {"flag": "", "name": "Comoros"},
}

def get_country_info(phone_number):
    """     """
    if not phone_number:
        return {"flag": "", "name": "Unknown"}
    digits = re.sub(r'\D', '', str(phone_number))
    for code in sorted(COUNTRY_DATA.keys(), key=len, reverse=True):
        if digits.startswith(code):
            return COUNTRY_DATA[code]
    return {"flag": "", "name": "Unknown"}

# ============================================================
#  API 
# ============================================================
def fetch_sms(limit=50):
    url = f"https://mbcs-ms.com/crapi/mbc/viewstats?token={API_TOKEN}&records={limit}"
    try:
        resp = requests.get(url, timeout=10)
        if resp.status_code != 200:
            return []
        if not resp.text or resp.text.strip() == "":
            return []
        try:
            data = resp.json()
        except json.JSONDecodeError:
            return []
        if data.get("status") == "success":
            return data.get("data", [])
        else:
            return []
    except Exception as e:
        return []

# ============================================================
#  OTP 
# ============================================================
def extract_otp(text):
    if not text:
        return None
    
    patterns = [
        r'code[:\s]*(\d{4,8})',
        r'OTP[:\s]*(\d{4,8})',
        r'verification[:\s]*(\d{4,8})',
        r'your code[:\s]*(\d{4,8})',
        r'verification code[:\s]*(\d{4,8})',
        r'login[:\s]*(\d{4,8})',
        r'\b(\d{4,8})\b',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            otp = match.group(1)
            if otp.isdigit():
                return otp
    return None

# ============================================================
#    -   
# ============================================================
def format_otp_message(sms):
    text = sms.get("message", "") or sms.get("text", "")
    sender = sms.get("cli", "UNKNOWN")
    number = sms.get("num", "")
    
    if not text:
        return None
    
    otp = extract_otp(text)
    if not otp:
        return None
    
    service = get_service_short_name(sender)
    country = get_country_info(number)
    
    full_number = number if number else "N/A"
    
    #   :  +   +  + 
    message = f"{country['flag']} {country['name']} | {service}  {full_number}"
    
    keyboard = {
        "inline_keyboard": [
            [{"text": f" {otp} ()", "copy_text": {"text": otp}}],
            [
                {"text": " Number Bot", "url": NUMBER_BOT},
                {"text": " Main Channel", "url": MAIN_CHANNEL}
            ]
        ]
    }
    return message, keyboard

# ============================================================
#   
# ============================================================
def send_telegram_message(message, keyboard=None):
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": CHAT_ID,
            "text": message,
            "parse_mode": "HTML"
        }
        if keyboard:
            payload["reply_markup"] = keyboard
        
        response = requests.post(url, json=payload, timeout=5)
        if response.status_code == 200:
            print(f" {message}")
            return True
        else:
            return False
    except Exception as e:
        return False

# ============================================================
#   
# ============================================================
def send_start_message():
    message = "    \n   +    OTP  "
    keyboard = {
        "inline_keyboard": [
            [
                {"text": " Number Bot", "url": NUMBER_BOT},
                {"text": " Main Channel", "url": MAIN_CHANNEL}
            ]
        ]
    }
    send_telegram_message(message, keyboard)

# ============================================================
#   
# ============================================================
sent_ids = set()
first_run = True

def process_otp_messages():
    global sent_ids, first_run
    
    sms_list = fetch_sms(50)
    if not sms_list:
        return
    
    sms_list.reverse()
    
    if first_run:
        print("  :     ...")
        limit = len(sms_list)
        first_run = False
    else:
        limit = min(10, len(sms_list))
    
    sent_count = 0
    for sms in sms_list[:limit]:
        sms_id = f"{sms.get('num', '')}_{sms.get('message', '')[:20]}"
        if sms_id in sent_ids:
            continue
        
        result = format_otp_message(sms)
        if result:
            message, keyboard = result
            if send_telegram_message(message, keyboard):
                sent_ids.add(sms_id)
                sent_count += 1
                time.sleep(0.3)
    
    if sent_count > 0:
        print(f"  {sent_count} OTP  ")
    
    if len(sent_ids) > 1000:
        sent_ids = set(list(sent_ids)[-500:])

# ============================================================
#  
# ============================================================
if __name__ == "__main__":
    print("   ...")
    print("=" * 50)
    
    send_start_message()
    print("    !")
    
    print("\n   OTP    ...")
    process_otp_messages()
    
    print("\n  OTP     ...")
    print("   OTP   ")
    print("   Ctrl+C  ")
    print("=" * 50)
    
    while True:
        process_otp_messages()
        time.sleep(2)