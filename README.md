# 🚛 Weather-Aware Truck Routing System

### Intelligent Route Planning | Real-Time Weather Monitoring | Risk-Based Route Optimization

**Making Truck Transportation Smarter, Safer, and More Efficient**

---

## 🌟 Project Overview

The **Weather-Aware Truck Routing System** is an intelligent transportation and route optimization platform designed to help truck drivers and logistics operators identify safer and more efficient routes based on weather conditions and potential road risks.

Traditional navigation systems primarily focus on distance and travel time. However, heavy trucks face additional challenges such as severe weather, hazardous road conditions, and unexpected environmental changes.

Our system addresses these challenges by integrating route planning, weather forecasting, checkpoint-based risk analysis, and intelligent route recommendations into a single platform.

Users can enter their origin, destination, departure time, and truck load details to receive alternative routes with weather information and risk assessments.

## 🎯 Project Objectives

- Develop a weather-aware truck route planning platform.
- Identify alternative routes between selected locations.
- Retrieve weather information along route checkpoints.
- Calculate potential risks using weather-related parameters.
- Recommend safer routes through risk analysis.
- Present route and weather information through an interactive dashboard.
- Improve transportation safety and decision-making.

## ✨ Key Features

### 1. 🗺️ Intelligent Route Planning
- Enter origin and destination locations.
- Generate alternative routes.
- Analyze route distance and estimated travel duration.
- Compare multiple route options.
- Identify the recommended route.

### 2. 🌦️ Weather Monitoring
- Retrieve weather information for route checkpoints.
- Monitor environmental conditions.
- Display relevant weather parameters.
- Identify weather conditions that may affect transportation.

### 3. ⚠️ Risk Assessment Engine
- Evaluate weather-related risks at checkpoints.
- Calculate risk levels using backend analysis.
- Identify potentially risky route sections.
- Present risk information for better decision-making.

### 4. 🚦 Smart Route Recommendation
- Compare alternative routes.
- Analyze checkpoint risk information.
- Recommend a suitable route based on calculated risk.
- Help logistics operators make informed routing decisions.

### 5. 📊 Interactive Dashboard
- React-based user interface.
- Route planning interface.
- Weather monitoring section.
- Risk visualization.
- System status and settings pages.
- Organized navigation and reusable UI components.

### 6. ⚙️ Settings and User Management
- Dedicated settings interface.
- User management page.
- Backend API integration.
- Centralized application configuration.

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React.js, JavaScript, HTML5, CSS3 |
| Build Tool | Vite |
| Backend | Python, Django |
| API | Django REST Framework / Django API endpoints |
| Routing Service | OSRM |
| Weather Service | Open-Meteo |
| HTTP Client | Axios, Requests |
| Testing | Django Automated Tests |
| Version Control | Git and GitHub |
| API Testing | Postman |

## 🏗️ System Architecture

```mermaid
flowchart TB
    U(["USER"])

    subgraph FRONTEND["FRONTEND - React + Vite"]
        UI["React Dashboard"]
        RP["Route Planning"]
        WM["Weather Monitoring"]
        RV["Route Visualization"]
    end

    subgraph BACKEND["BACKEND - Python + Django"]
        API["Django API"]
        RM["Routing Module"]
        CP["Checkpoint Generator"]
        WS["Weather Service"]
        RE["Risk Assessment Engine"]
        RA["Route Analysis & Recommendation"]
    end

    OSRM[("OSRM Routing Service")]
    METEO[("Open-Meteo Weather API")]

    U --> UI
    UI --> RP
    UI --> WM
    RP --> API
    WM --> API
    API --> RM
    RM <--> OSRM
    RM --> CP
    CP --> WS
    WS <--> METEO
    WS --> RE
    RE --> RA
    RA --> API
    API --> RV
    RV --> UI
```

## 📁 Project Structure

```text
Weather-Aware-Truck-Routing/
│
├── backend/
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── routing/
│   │   ├── analysis.py
│   │   ├── checkpoints.py
│   │   ├── services.py
│   │   ├── tests.py
│   │   └── urls.py
│   │
│   ├── weather/
│   ├── risk_engine/
│   ├── requirements.txt
│   └── manage.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── screenshots/
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

Install the following:

- Python 3.12 or later
- Node.js and npm
- Git
- Visual Studio Code
- Internet connection for external routing and weather services

### 1. Clone the Repository

```bash
git clone https://github.com/Pri-96-create/Weather-Aware-Truck-Routing.git
```

Navigate into the project:

```bash
cd Weather-Aware-Truck-Routing
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Configure the Django secret key:

```powershell
$env:DJANGO_SECRET_KEY = "your-development-secret-key"
```

Run database migrations:

```bash
python manage.py migrate
```

Check the Django configuration:

```bash
python manage.py check
```

Start the backend server:

```bash
python manage.py runserver 127.0.0.1:8000
```

Backend address:

`http://127.0.0.1:8000/`

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Configure the local API URL in `frontend/.env`:

```env
VITE_API_URL=http://127.0.0.1:8000/api/
```

Start the frontend development server:

```bash
npm run dev
```

Frontend address:

`http://localhost:5173/`

### 4. Frontend and Backend Integration

The React frontend communicates with the Django backend through API requests.

For local development, the API base URL is:

```text
http://127.0.0.1:8000/api/
```

Keep both frontend and backend development servers running while testing the complete application.

**Important:** Environment files containing secret keys should not be committed to GitHub.

## 🔄 Application Workflow

1. The user opens the web application.
2. The user enters the origin and destination.
3. The user provides the required truck and departure details.
4. The frontend sends the route request to the Django backend.
5. The routing module retrieves alternative routes.
6. Checkpoints are generated along the available routes.
7. The weather module retrieves weather information for checkpoints.
8. The risk engine calculates checkpoint risk.
9. The system compares the available routes.
10. The backend returns route information and its recommendation.
11. The frontend displays the results through the dashboard.

## 🧪 Testing

Backend automated tests can be executed using:

```bash
python manage.py test
```

Django configuration can be checked using:

```bash
python manage.py check
```

## 🌐 External Services

| Service | Purpose |
|---|---|
| OSRM | Route generation and alternative routes |
| Open-Meteo | Weather information and forecasts |

These services provide external data used by the routing and weather modules.

## 💡 Real-World Applications

- Logistics and transportation companies.
- Long-distance truck operators.
- Supply chain management.
- Fleet management systems.
- Weather-sensitive transportation planning.
- Transportation safety analysis.

## 🔮 Future Enhancements

- AI/ML-based road risk prediction.
- Live traffic integration.
- Real-time vehicle tracking.
- Accident-prone zone identification.
- Advanced route optimization using multiple parameters.
- Historical weather data analysis.
- Fuel consumption and cost estimation.
- Mobile application for truck drivers.
- Driver alerts for hazardous weather conditions.

## 👩‍💻 Development Team

This project is developed collaboratively with separate frontend and backend responsibilities.

**Backend Development**
- Django backend development.
- Route analysis and checkpoint generation.
- Weather service integration.
- Risk calculation and route recommendation.
- API development and automated testing.

**Frontend Development**
- React application development.
- Dashboard and user interface.
- Route planning pages.
- Weather and risk information presentation.
- Frontend-backend API integration.

## 📌 Project Information

| Detail | Information |
|---|---|
| Project Name | Weather-Aware Truck Routing System |
| Domain | Transportation and Logistics |
| Project Type | Full-Stack Web Application |
| Frontend | React.js |
| Backend | Python Django |
| Routing | OSRM |
| Weather | Open-Meteo |
| Repository | [GitHub Repository](https://github.com/Pri-96-create/Weather-Aware-Truck-Routing) |

## 📸 Project Screenshots

### 1. Dashboard
![Dashboard](screenshots/Dashboard%20page.png)

### 2. Route Planning
![Route Planning](screenshots/Route%20Planning%20page.png)

### 3. Route Search Results
![Route Search Results](screenshots/Route%20Search%20Results.png)

### 4. Weather Monitoring
![Weather Monitoring](screenshots/Weather%20Monitoring%20page.png)

### 5. Risk Analysis
![Risk Analysis](screenshots/Risk%20Analysis.png)

### 6. Route Map
![Route Map](screenshots/Route%20Map.png)

### 7. Settings
![Settings](screenshots/Settings%20page.png)

### 8. Backend API Response
![Backend API Response](screenshots/Backend%20API%20response.png)

## 🚀 Live Demo

[**Click Here to Visit Weather-Aware Truck Routing Website**](https://weather-aware-truck-routing-bice-one.vercel.app/)

## 🔗 Project Links

- [GitHub Repository](https://github.com/Pri-96-create/Weather-Aware-Truck-Routing)
- [Live Website](https://weather-aware-truck-routing-bice-one.vercel.app/)
- [Backend API](https://weather-aware-truck-routing-api-29wl.onrender.com)


## 🎥 Project Demo Video

Watch the complete project demonstration:

[![Watch Demo](https://img.shields.io/badge/Watch-Loom%20Demo-purple?style=for-the-badge&logo=loom)](https://www.loom.com/share/de7b81789fe84372b27442902e0a790e)

## 📜 License

This project is developed for educational and academic purposes.

---

**🚛 Weather-Aware Truck Routing System**

*Smarter Routes. Safer Journeys. Better Decisions.*
