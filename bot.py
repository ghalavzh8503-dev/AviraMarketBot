import os
import time
import requests

TOKEN = os.environ.get("RUBIKA_TOKEN")
BASE_URL = f"https://botapi.rubika.ir/v3/{TOKEN}"

def send_message(chat_id, text):
    requests.post(
        f"{BASE_URL}/sendMessage",
        json={"chat_id": chat_id, "text": text},
        timeout=30
    )

def main():
    offset = None

    while True:
        try:
            response = requests.post(
                f"{BASE_URL}/getUpdates",
                json={"limit": 20, "offset_id": offset},
                timeout=30
            ).json()

            if response.get("status") != "OK":
                print(response)
                time.sleep(10)
                continue

            data = response.get("data", {})
            updates = data.get("updates", [])

            for update in updates:
                offset = update.get("update_id", offset)
                message = update.get("new_message", {}).get("message", {})
                chat_id = message.get("chat_id")
                text = message.get("text", "").strip()

                if not chat_id:
                    continue

                if text == "/start":
                    send_message(
                        chat_id,
                        "🌿 به آویرا مارکت خوش آمدید!\n\n"
                        "سلامتی، زیبایی و سبک زندگی سالم با انتخاب آگاهانه.\n\n"
                        "۱. معرفی محصولات\n"
                        "۲. مشاوره سلامتی\n"
                        "۳. آموزش طب سنتی\n"
                        "۴. همکاری و کسب درآمد\n\n"
                        "برای ارتباط با مشاور، پیام خود را ارسال کنید.\n"
                        "مشاور: خانم گلاویژ ملا امینی"
                    )

                elif text in ["سلام", "سلام وقت بخیر"]:
                    send_message(chat_id, "🌹 سلام و خوش آمدید. چطور می‌توانیم راهنمای شما باشیم؟")

                else:
                    send_message(
                        chat_id,
                        "پیام شما دریافت شد. 🌷\n"
                        "به‌زودی برای راهنمایی بیشتر پاسخ‌گو خواهیم بود."
                    )

        except Exception as error:
            print(error)
            time.sleep(10)

if __name__ == "__main__":
    main()
