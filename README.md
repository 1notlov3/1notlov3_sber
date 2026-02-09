# 1notlov3_sber

Desktop clone/prototype of Sber app UI built with Python (Tkinter/CustomTkinter).

## Overview

The project simulates mobile banking flows (home, cards, payments, exchange, history, etc.) with a desktop UI and data layer connected to a Microsoft Access database.

## Demo

![Sber desktop demo](docs/demo/sber-demo.gif)

Source recording included in repo: `sber.mp4`.

## Features

- Login screen and user entry flow
- Home dashboard and navigation sections
- Cards / payments / exchange / history screens
- UI assets organized by feature folders

## Stack

- Python
- Tkinter + CustomTkinter
- pyodbc
- Microsoft Access (`.accdb`)

## Setup

```bash
pip install customtkinter pyodbc
python login.py
```

## Current run status (Linux/CI)

The app was not fully runnable in this environment because it requires:

- Microsoft Access ODBC driver
- Local Windows-specific DB path (`E:\Sber\Бд.accdb` in code)

## TODO for full local run/demo refresh

- [ ] Replace hardcoded DB path with configurable relative path
- [ ] Add cross-platform DB option (SQLite/MySQL)
- [ ] Re-capture end-to-end GIF from fully interactive run
