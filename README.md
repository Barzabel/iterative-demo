# Калькулятор · Итеративная модель

## Установка

Нужен Python 3.10 или новее. Проверено с Python 3.11.15. Для запуска достаточно стандартной библиотеки. Для тестов установите pytest в виртуальное окружение.

```sh
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# Linux и macOS
# source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Примеры из корня проекта

| Команда | Результат |
| --- | --- |
| `python src/cli.py add 2 3` | 5.0 |
| `python src/cli.py sub 0 5` | -5.0 |
| `python src/cli.py mul -2 3` | -6.0 |
| `python src/cli.py div 5 2` | 2.5 |

Альтернативный вызов модуля — `python -m src.cli add 2 3`.

## Проверка

```sh
python -m pytest tests/ -q
```
