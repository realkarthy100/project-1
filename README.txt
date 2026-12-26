KM TRACKER (Flask + SQLite)

REQUIREMENTS
- Python 3.9 or newer
- Internet is not required after Flask is installed.

RUN IN VS CODE
1. Extract this ZIP file.
2. Open the extracted KM_Tracker folder in VS Code.
3. Open Terminal > New Terminal. Make sure the terminal is inside this folder.
4. (Optional) Create a virtual environment:
   Windows: py -m venv .venv
   Windows PowerShell: .\.venv\Scripts\Activate.ps1
5. Install Flask:
   py -m pip install -r requirements.txt
6. Start the app:
   py app.py
7. Open http://127.0.0.1:5000 in your browser.

DATABASE
- km_tracker.db is created automatically in the project folder when the app starts.
- The database table is named kilometers.
- Entries are sorted from highest KM to lowest KM.
- Deleting an entry removes it from SQLite.

IMPORTANT
- Keep the Flask terminal running while using the website.
- This project is local. GitHub Pages cannot run the Python backend.
- For public deployment, use a Python-compatible host and persistent disk/database.
