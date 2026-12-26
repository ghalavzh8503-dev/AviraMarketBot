import os
import time
import requests

TOKEN = os.environ.get("RUBIKA_TOKEN")

if not TOKEN:
    raise ValueError("توکن ربات تنظیم نشده است.")

BASE_URL = f"https://botapi.rubika.ir/v3/{TOKEN}"


def send_message(chat_id, text):
    response = requests.post(
        f"{BASE_URL}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": text
        },
        timeout=30
    )

    print("نتیجه ارسال:", response.text)


def main():

    print("ربات آویرا مارکت فعال شد.")

    offset_id = None
    start_time = time.time()

    while time.time() - start_time < 300:

        payload = {"limit": 100}

        if offset_id:
            payload["offset_id"] = offset_id

        response = requests.post(
            f"{BASE_URL}/getUpdates",
            json=payload,
            timeout=30
        )

        result = response.json()

        print("نتیجه دریافت:", result)

        if result.get("status") != "OK":
            print("خطا در دریافت پیام")
            time.sleep(3)
            continue

        data = result.get("data", {})

        offset_id = data.get("next_offset_id", offset_id)

        updates = data.get("updates", [])

        for update in updates:

            if update.get("type") != "NewMessage":
                continue

            message = update.get("new_message", {})

            chat_id = update.get("chat_id")
            text = message.get("text", "").strip()

            if not chat_id or not text:
                continue

            print("پیام جدید:", text)

            if text == "/start":

                send_message(
                    chat_id,
                    "🌿 به آویرا مارکت خوش آمدید!\n\n"
                    "سلامتی، زیبایی و سبک زندگی سالم.\n\n"
                    "۱. معرفی محصولات\n"
                    "۲. مشاوره سلامتی\n"
                    "۳. آموزش طب سنتی\n"
                    "۴. همکاری و کسب درآمد\n\n"
                    "برای راهنمایی بیشتر پیام خود را ارسال کنید.\n\n"
                    "مشاور: خانم گلاویژ ملا امینی"
                )

            elif text in ["سلام", "سلام وقت بخیر"]:

                send_message(
                    chat_id,
                    "🌹 سلام و خوش آمدید.\n"
                    "چطور می‌توانیم راهنمای شما باشیم؟"
                )

            else:

                send_message(
                    chat_id,
                    "پیام شما دریافت شد. 🌷\n"
                    "به‌زودی برای راهنمایی بیشتر پاسخ‌گو خواهیم بود."
                )

        time.sleep(3)

    print("پایان دوره آزمایشی ربات.")


if __name__ == "__main__":
    main()
