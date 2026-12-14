# Priti Pallabi Swain | Data Analyst Portfolio

A responsive portfolio built with HTML, CSS, JavaScript, Python Flask and SQLite, focused on Priti’s developing data analysis skills.

## 1. Requirements
- Python 3.9 or newer
- VS Code (recommended)
- A web browser

## 2. Open the project
1. Extract `MyPortfolio.zip`.
2. Open the extracted `MyPortfolio` folder in VS Code.
3. Open the VS Code terminal in that folder.

## 3. Create and activate a virtual environment

Windows PowerShell:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:
```bat
venv\Scripts\activate
```

## 4. Install Flask
```bash
pip install -r requirements.txt
```

## 5. Run the website
```bash
python app.py
```
Open this address in your browser:
http://127.0.0.1:5000

The SQLite database `portfolio.db` is created automatically when the app starts.

## 6. Customize your portfolio
Open `templates/index.html` and update:
- Name and introduction
- Education details and expected graduation year
- Data analysis skills and tools (keep only skills you can explain)
- Project questions, dataset sources, analysis, findings and recommendations
- Certificate titles, issuers, dates and verification links
- Project descriptions and project status
- Certificate details
- GitHub and LinkedIn URLs (replace the `#` placeholders)

You can add your own photo in `static/images/` and replace the `PS` initials block in the hero section with an image.

## 7. Contact form
The form saves name, email and message in the local `portfolio.db` SQLite database.
It does not send email. Do not publish this demo form as an email service without adding suitable email delivery, spam protection, HTTPS and deployment security.

## Important before deployment
- Change `app.secret_key` in `app.py` to a secure random value stored in an environment variable.
- Set `debug=False`.
- Use a production WSGI server and HTTPS.
- Add your real social links and review all project claims.
- Never publish private information such as your home address, personal phone number or passwords.


### Adding certificates
Add each genuine certificate in the `#certificates` section of `templates/index.html`. Include the exact title, issuing organization, completion date and (if available) a verification link. You can store certificate PDFs or images in `static/certificates/` and link to them using Flask’s `url_for('static', filename='certificates/your-file.pdf')`. Do not upload certificates containing private ID numbers or personal data.

### Data analyst portfolio projects
For each project, state the business question, dataset and source, cleaning steps, tools used, key findings and recommendation. Link to a dashboard or GitHub repository when available. Label unfinished work clearly as in development.


## Deploy on Render
1. Push the project to GitHub.
2. In Render, create a **Web Service** and connect the GitHub repository.
3. Select the `main` branch and Python runtime.
4. Set the build command to `pip install -r requirements.txt`.
5. Set the start command to `gunicorn app:app`.
6. Add a `SECRET_KEY` environment variable in Render. Generate a private value locally with `python -c "import secrets; print(secrets.token_hex(32))"` and paste it into Render; do not commit it to GitHub.

The contact form stores messages in SQLite and does not email them. Render's default filesystem is temporary, so messages can be lost after a restart or deploy. Use persistent storage or a managed database if you need to keep submitted messages.
