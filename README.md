# Endangered & Extinct Animals GUI

A Python GUI application to view and learn about endangered and extinct animals.

## Features

- Browse 20 critically endangered and endangered animals
- Browse 20 extinct animals
- Filter animals by conservation status
- Search animals by name or scientific name
- Shuffle animals for random display
- Detailed information cards with habitat, threats, and population data

## Requirements

- Python 3.7+
- tkinter (usually comes with Python)
- Pillow

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application (always use venv):
```bash
source venv/bin/activate
python main.py
```

Or in one line:
```bash
source venv/bin/activate && python main.py
```

## Project Structure

- `main.py` - Main application and GUI implementation
- `animals_data.py` - Animal data (endangered and extinct species)
- `requirements.txt` - Python dependencies

## Conservation Status

- **Critically Endangered**: Extremely high risk of extinction
- **Endangered**: High risk of extinction
- **Extinct**: No living individuals remain

