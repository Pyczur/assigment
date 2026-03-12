# Flask GeoTIFF App

This project provides:
- Public user front-end at `/`
- Protected admin area at `/admin`

## 1) Install dependencies

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2) Run the app

```powershell
python app.py
```

## 3) Open URLs

- User area: `http://127.0.0.1:5000/`
- Admin login: `http://127.0.0.1:5000/admin/login`

Default admin credentials:
- Username: `admin`
- Password: `admin123`

## 4) Change admin credentials

Set environment variables before running:

```powershell
$env:ADMIN_USERNAME="your_admin_user"
$env:ADMIN_PASSWORD="your_admin_password"
$env:FLASK_SECRET_KEY="replace-with-a-strong-key"
python app.py
```

## 5) Change GeoTIFF path later

Edit `GEOTIFF_PATH` in `config.py`.
