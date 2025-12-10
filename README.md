# Тестовое задание: проверка email-доменов + мини-интеграция с Telegram + архитектура

В архиве:
- `domain_check.py` — скрипт проверки MX-записей доменов email.
- `telegram_send.py` — скрипт отправки текста из `.txt` в приватный Telegram-чат через бота.
- `main.py` — единая точка входа.
- `architecture.md` — архитектурное решение (0,5–1 страница).
- `requirements.txt`, `.env.example`.
- примеры входных файлов: `emails_sample.txt`, `message_sample.txt`.

## Быстрый старт (одной командой)

Для запуска выполните:

```bash
python -m pip install -r requirements.txt && python main.py check-domains --file emails_sample.txt
```

Эта команда установит зависимости и запустит демонстрацию задания №1 на примере.

## Задание 1. Проверка email-доменов

Проверка списка из файла:

```bash
python main.py check-domains --file emails_sample.txt
```

Проверка списка прямо в командной строке:

```bash
python main.py check-domains test@gmail.com support@yandex.ru
```

Вывод:

```
<email>    <статус>
```

Статусы строго по ТЗ:
- «домен валиден»
- «домен отсутствует»
- «MX-записи отсутствуют или некорректны»

## Задание 2. Мини-интеграция с Telegram

1) Скопируйте `.env.example` в `.env` и заполните:

- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

2) Отправьте любой текстовый файл:

```bash
python main.py send-telegram --file message_sample.txt
```

Если всё настроено корректно, увидите сообщение `Сообщение отправлено.`

## Задание 3. Архитектура

Текст решения находится в `architecture.md`.

## Примечания

- Скрипты преднамеренно простые и без UI.
- Для проверки MX используется библиотека `dnspython`.
