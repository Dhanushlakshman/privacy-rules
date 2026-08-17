# DigiDARA Jobs Privacy Policy

Standalone public Flask service for the DigiDARA Jobs Privacy Policy. It does
not contain the Job Agent, OAuth credentials, database configuration, user
data, or application automation.

## Local check

```powershell
py -3.10 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m unittest discover -s tests
.venv\Scripts\python.exe app.py
```

Open `http://localhost:5000/privacy`.

## Render

Create a Render Blueprint from this repository or create a Python Web Service
using the commands in `render.yaml`. Before deployment, set a monitored
`PRIVACY_CONTACT_EMAIL` in Render.

The public URL is:

```text
https://<YOUR_RENDER_SERVICE_NAME>.onrender.com/privacy
```
