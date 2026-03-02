# PDF Decrypter

A web-based tool to decrypt password-protected PDF files using brute force or manual password entry.

## Features

- **Manual Password Entry**: Try a known password
- **Brute Force Attack**: Automatically try combinations (numeric and lowercase)
- **Web Interface**: Easy-to-use GUI
- **Fast**: Uses pikepdf library for efficient PDF handling

## Installation

### Prerequisites
- Python 3.7+
- qpdf library

### macOS
```bash
brew install qpdf
pip install -r requirements.txt
```

### Linux
```bash
sudo apt-get install qpdf
pip install -r requirements.txt
```

## Usage

1. Start the server:
```bash
python app.py
```

2. Open browser: `http://localhost:5000`

3. Upload your encrypted PDF

4. Choose method:
   - **Manual**: Enter password and click "Try Password"
   - **Brute Force**: Set max length and click "Start Brute Force"

5. Download decrypted PDF when successful

## Brute Force Details

- Tries empty password first
- Then numeric passwords (0-9999999)
- Then lowercase letters (a-zzzz)
- Max length configurable (1-8 characters)

**Warning**: Brute force can take a long time for longer passwords.

## Legal Notice

This tool is for recovering YOUR OWN forgotten passwords only. Do not use on files you don't own or have permission to access.

## License

MIT
