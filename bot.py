import os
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

    print("نتیجه ارسال پیام:", response.text)


def main():

    print("ربات آویرا مارکت شروع به کار کرد.")

    response = requests.post(
        f"{BASE_URL}/getUpdates",
        json={"limit": 20},
        timeout=30
    )

    result = response.json()

    print("نتیجه دریافت پیام:", result)

    if result.get("status") != "OK":
        raise RuntimeError(f"خطا در دریافت پیام: {result}")

    data = result.get("data", {})
    updates = data.get("updates", [])

    print("تعداد پیام‌های دریافت‌شده:", len(updates))

    for update in updates:

        if update.get("type") != "NewMessage":
            continue

        message = update.get("new_message", {})

        chat_id = update.get("chat_id") or message.get("chat_id")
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

            send_message(
                chat_id,
                "🌹 سلام و خوش آمدید. چطور می‌توانیم راهنمای شما باشیم؟"
            )

        else:

            send_message(
                chat_id,
                "پیام شما دریافت شد. 🌷\n"
                "به‌زودی برای راهنمایی بیشتر پاسخ‌گو خواهیم بود."
            )

    print("اجرای آزمایشی ربات به پایان رسید.")


if __name__ == "__main__":
    main()
