# Security Toolkit

A Flask web application that provides various security and utility tools:

- QR Code Generator
- IP Address Malicious Lookup
- Email Breach Checker
- About Me Page

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/security-toolkit.git
   cd security-toolkit
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install the requirements:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your API keys:

   ```
   ABUSEIPDB_API_KEY=your_api_key_here
   HIBP_API_KEY=your_api_key_here  # If you have one
   ```

5. Run the application:

   ```bash
   python app.py
   ```

6. Open your browser and go to `http://127.0.0.1:5000/`.

## Features

### QR Code Generator

Generate QR codes for URLs, text, or any other content.

### IP Address Lookup

Check if an IP address is associated with malicious activity using the ipapi.is service.

### Email Breach Checker

Check if an email has been involved in known data breaches using the LeakCheck API.

### About Me

Information about the developer and the project.

## Technologies Used

- Python
- Flask
- HTML/CSS
- ipapi.is API
- LeakCheck API
- QR Code generation (Google Charts API)
- Gunicorn for deployment

## License

MIT License"# Security-Toolkit" 
