#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Мини-интеграция с Telegram.

Требования тестового задания:
- принимает текст из файла .txt;
- отправляет этот текст в выбранный приватный Telegram-чат через Telegram-бота.

Использование:
  python telegram_send.py --file message.txt

Настройка:
1) Создайте бота через @BotFather и получите токен.
2) Добавьте бота в приватный чат.
3) Узнайте chat_id:
   - самый простой путь для теста: напишите боту любое сообщение,
     затем откройте:
     https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates
     и посмотрите поле chat.id.
   - либо используйте @RawDataBot / @userinfobot.

4) Создайте файл .env на основе .env.example и заполните:
   TELEGRAM_BOT_TOKEN
   TELEGRAM_CHAT_ID
"""

import argparse
import os
import sys
from typing import Optional

import requests
from dotenv import load_dotenv


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def send_message(token: str, chat_id: str, text: str) -> None:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "disable_web_page_preview": True,
    }
    r = requests.post(url, json=payload, timeout=15)
    if not r.ok:
        raise RuntimeError(f"Telegram API error: {r.status_code} {r.text}")


def main(argv_override=None) -> int:
    load_dotenv()

    parser = argparse.ArgumentParser(description="Отправка текста из .txt в приватный Telegram-чат.")
    parser.add_argument("--file", "-f", required=True, help="Путь к .txt файлу с текстом для отправки.")
    args = parser.parse_args(argv_override[1:] if argv_override else None)

    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("Не заданы TELEGRAM_BOT_TOKEN и/или TELEGRAM_CHAT_ID. Заполните .env.", file=sys.stderr)
        return 2

    if not os.path.exists(args.file):
        print(f"Файл не найден: {args.file}", file=sys.stderr)
        return 2

    text = read_text(args.file)
    if not text:
        print("Файл пустой. Нечего отправлять.", file=sys.stderr)
        return 1

    try:
        send_message(token, chat_id, text)
    except Exception as e:
        print(f"Ошибка отправки: {e}", file=sys.stderr)
        return 1

    print("Сообщение отправлено.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
