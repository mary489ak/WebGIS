# 🌐 WebGIS: Spatial Data Visualization

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A modular and high-performance **WebGIS platform** built with **Flask** and **Leaflet.js**. This tool provides a professional interface for visualizing and managing spatial datasets retrieved dynamically from GeoServer.

---

## ✨ Key Features

* **Dynamic Layer Management**: Fetches and toggles vector/raster layers directly from GeoServer.
* **Glassmorphism UI**: Modern "Dark Charcoal" sidebar with blur effects for a focused mapping experience.
* **Real-time Search**: Quick filtering of spatial layers.
* **Modular Architecture**: Clean separation of concerns between Map Logic, UI, and Backend API.
* **Secure Environment**: Sensitive credentials managed via `.env` variables.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Backend** | Python (Flask) |
| **Frontend** | JavaScript (ES6), HTML5, CSS3 (Glassmorphism) |
| **GIS Engine** | Leaflet.js & GeoServer |
| **Storage** | PostGIS (Optional) |

---

## 🚀 Quick Start

### 1. Install Dependencies
Run the following command to install the required Python packages:

```bash
pip install flask requests python-dotenv
```

### 2. Configure Environment
Create a file named `.env` in your project root directory and add your GeoServer credentials:

```ini
# GeoServer Credentials
GEOSERVER_USER=admin
GEOSERVER_PASSWORD=your_password
GEOSERVER_URL=http://localhost:8080/geoserver

# Flask Security
SECRET_KEY=your_random_secret_string_here
```
### 3. Run the Application
Start the Flask server:
```bash
python app.py

##🔗 Open your browser and visit: http://localhost:5000
```
#📂 Project Structure

```text
├── app.py              # Flask server & API routing logic
├── gis_manager.py      # GeoServer integration & data fetching
├── .env                # environment variables (credentials)
├── static/
│   ├── js/             # Modular JS (MapManager, UIManager, AnalysisTools)
│   └── css/            # Custom Glassmorphism & Charcoal styling
└── templates/          # HTML templates (index.html)
```