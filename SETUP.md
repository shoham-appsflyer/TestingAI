# Setup Instructions

## System Requirements

- Python 3.7+
- tkinter (GUI framework)

### Installing System Dependencies

#### macOS
```bash
brew install python-tk@3.13
```

#### Ubuntu/Debian
```bash
sudo apt-get install python3-tk
```

#### Windows
tkinter is usually bundled with Python. No additional installation needed.

## Project Setup

1. **Create virtual environment:**
```bash
python3 -m venv venv
```

2. **Activate virtual environment:**

macOS/Linux:
```bash
source venv/bin/activate
```

Windows:
```bash
venv\Scripts\activate
```

3. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run the application:**
```bash
python main.py
```

## Troubleshooting

### "No module named '_tkinter'"
You need to install tkinter at the system level (see System Dependencies above).

### "No module named 'PIL'"
Make sure you activated the virtual environment and ran `pip install -r requirements.txt`.

