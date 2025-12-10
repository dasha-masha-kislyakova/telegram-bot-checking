#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Проверка email-доменов на наличие MX-записей.

Требования тестового задания:
- принимает список email-адресов;
- проверяет наличие MX-записей домена;
- выводит статус для каждого адреса:
  - «домен валиден»;
  - «домен отсутствует»;
  - «MX-записи отсутствуют или некорректны».

Использование:
  python domain_check.py test@example.com foo@google.com
  python domain_check.py --file emails.txt

Формат файла:
  один email на строку

Выход:
  <email>\t<status>
"""

import argparse
import os
import re
import sys
from typing import List

try:
    import dns.resolver
    import dns.exception
except ImportError:  # pragma: no cover
    print("Не найден пакет dnspython. Установите зависимости: pip install -r requirements.txt", file=sys.stderr)
    raise


EMAIL_RE = re.compile(r"^[^@\s]+@([^@\s]+\.[^@\s]+)$")


def extract_domain(email: str) -> str:
    email = email.strip()
    m = EMAIL_RE.match(email)
    if not m:
        return ""
    return m.group(1).lower()


def load_emails_from_file(path: str) -> List[str]:
    emails: List[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            emails.append(line)
    return emails


def build_resolver() -> "dns.resolver.Resolver":
    r = dns.resolver.Resolver(configure=True)
    timeout = float(os.getenv("DNS_TIMEOUT_SECONDS", "3"))
    lifetime = float(os.getenv("DNS_LIFETIME_SECONDS", "6"))
    r.timeout = timeout
    r.lifetime = lifetime
    return r


def check_domain_mx(domain: str, resolver: "dns.resolver.Resolver") -> str:
    """
    Возвращает один из статусов:
      - "домен валиден"
      - "домен отсутствует"
      - "MX-записи отсутствуют или некорректны"
    """
    if not domain:
        return "MX-записи отсутствуют или некорректны"

    try:
        answers = resolver.resolve(domain, "MX")
        mx_hosts = []
        for rdata in answers:
            exchange = str(getattr(rdata, "exchange", "")).strip()
            if exchange:
                mx_hosts.append(exchange)
        if mx_hosts:
            return "домен валиден"
        return "MX-записи отсутствуют или некорректны"

    except dns.resolver.NXDOMAIN:
        return "домен отсутствует"
    except dns.resolver.NoAnswer:
        return "MX-записи отсутствуют или некорректны"
    except dns.resolver.NoNameservers:
        return "MX-записи отсутствуют или некорректны"
    except dns.resolver.Timeout:
        return "MX-записи отсутствуют или некорректны"
    except dns.exception.DNSException:
        return "MX-записи отсутствуют или некорректны"


def iter_emails(args: argparse.Namespace) -> List[str]:
    emails: List[str] = []
    if args.file:
        if not os.path.exists(args.file):
            print(f"Файл не найден: {args.file}", file=sys.stderr)
            raise SystemExit(2)
        emails.extend(load_emails_from_file(args.file))
    emails.extend(args.emails or [])

    seen = set()
    uniq = []
    for e in emails:
        e = e.strip()
        if not e or e in seen:
            continue
        uniq.append(e)
        seen.add(e)
    return uniq


def main(argv_override=None) -> int:
    parser = argparse.ArgumentParser(description="Проверка MX-записей доменов для списка email.")
    parser.add_argument("emails", nargs="*", help="Список email-адресов через пробел.")
    parser.add_argument("--file", "-f", help="Путь к txt-файлу со списком email (по одному на строку).")
    args = parser.parse_args(argv_override[1:] if argv_override else None)

    emails = iter_emails(args)
    if not emails:
        print("Не переданы email. Укажите список или --file.", file=sys.stderr)
        return 1

    resolver = build_resolver()

    for email in emails:
        domain = extract_domain(email)
        status = check_domain_mx(domain, resolver)
        print(f"{email}\t{status}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
