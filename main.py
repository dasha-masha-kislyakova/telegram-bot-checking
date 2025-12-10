#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Единая точка входа для запуска решений тестового задания.

Примеры:
  python main.py check-domains --file emails.txt
  python main.py check-domains test@example.com foo@bar.com
  python main.py send-telegram --file message.txt
"""

import argparse
import sys

import domain_check
import telegram_send


def main() -> int:
    parser = argparse.ArgumentParser(description="Тестовое задание: email-домены + Telegram.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("check-domains", help="Проверка MX-записей доменов для списка email.")
    p1.add_argument("emails", nargs="*", help="Список email-адресов через пробел.")
    p1.add_argument("--file", "-f", help="Путь к txt-файлу со списком email (по одному на строку).")

    p2 = sub.add_parser("send-telegram", help="Отправка текста из .txt в Telegram-чат.")
    p2.add_argument("--file", "-f", required=True, help="Путь к .txt файлу с текстом для отправки.")

    args = parser.parse_args()

    if args.cmd == "check-domains":
        # Прокидываем аргументы в domain_check.main через искусственный argv
        argv = ["domain_check.py"]
        if args.file:
            argv += ["--file", args.file]
        argv += list(args.emails or [])
        return domain_check.main(argv_override=argv)

    if args.cmd == "send-telegram":
        argv = ["telegram_send.py", "--file", args.file]
        return telegram_send.main(argv_override=argv)

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
