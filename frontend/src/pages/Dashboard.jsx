
import { useState } from "react";
import {
  MapPin,
  Navigation,
  Truck,
  CloudRain,
  Route,
  ShieldCheck
} from "lucide-react";

import Header from "../components/Header";
import Sidebar from "../components/Sidebar";
import RouteMap from "./RouteMap";
import RouteForm from "../components/RouteForm";
import RouteCard from "../components/RouteCard";
import WeatherCard from "../components/WeatherCard";

import "./Dashboard.css";

function Dashboard() {
  const [searched, setSearched] = useState(false);
  const [tripDetails, setTripDetails] = useState(null);

  const routeOptions = [
    {
      name: "Route 1",
      type: "Fastest Route",
      distance: "--",
      duration: "--",
      weather: "Pending",
      riskLevel: "Pending",
      recommendation: "Waiting for backend analysis",
    },
    {
      name: "Route 2",
      type: "Safest Route",
      distance: "--",
      duration: "--",
      weather: "Pending",
      riskLevel: "Pending",
      recommendation: "Waiting for backend analysis",
    },
    {
      name: "Route 3",
      type: "Alternative Route",
      distance: "--",
      duration: "--",
      weather: "Pending",
      riskLevel: "Pending",
      recommendation: "Waiting for backend analysis",
    },
  ];

  const weatherData = {
    temperature: "--",
    rainfall: "--",
    windSpeed: "--",
    condition: "Pending",
    riskLevel: "Pending",
  };

  const handleSearch = (form) => {
    setTripDetails(form);
    setSearched(true);
  };

  return (
    <div className="dashboard-layout">
      <Sidebar />

      <main className="main-content">
        <Header />

        <section className="welcome-section">
          <div>
            <p className="eyebrow">SMART TRANSPORTATION SYSTEM</p>
            <h1>Weather-Aware Truck Routing</h1>
            <p>
              Plan safer and smarter journeys with weather intelligence.
            </p>
          </div>

          <div className="status-pill">
            <span></span> System Ready
          </div>
        </section>

        <section className="stats-grid">
          <div className="stat-card">
            <Navigation />
            <p>Route Planning</p>
            <h2>Smart Routes</h2>
          </div>

          <div className="stat-card">
            <CloudRain />
            <p>Weather Monitoring</p>
            <h2>Live Intelligence</h2>
          </div>

          <div className="stat-card">
            <ShieldCheck />
            <p>Safety Analysis</p>
            <h2>Risk Detection</h2>
          </div>

          <div className="stat-card">
            <Truck />
            <p>Transportation</p>
            <h2>Truck Tracking</h2>
          </div>
        </section>

        <section className="planning-card">
          <div className="section-heading">
            <div>
              <h2>Plan Your Journey</h2>
              <p>Enter your trip details to find suitable routes.</p>
            </div>

            <Route size={26} />
          </div>

          <RouteForm
            onSearch={handleSearch}
            loading={false}
          />
        </section>

        <section className="map-section">
          <div className="section-heading">
            <div>
              <h2>Route Map</h2>
              <p>View your journey on the map.</p>
            </div>

            <MapPin size={25} />
          </div>

          <RouteMap />
        </section>

        {searched && tripDetails && (
          <>
            <div className="result-message">
              <h3>Journey Details Submitted</h3>

              <p>
                {tripDetails.origin} → {tripDetails.destination}
              </p>

              <p>Departure: {tripDetails.departure}</p>

              <p>Load: {tripDetails.loadWeight} tonnes</p>

              <p>
                Actual route and weather analysis will appear
                after backend integration.
              </p>
            </div>

            <section className="route-results">
              <h2>Available Route Options</h2>

              <p>
                Compare alternative routes for your journey.
              </p>

              <div className="route-results-grid">
                {routeOptions.map((route, index) => (
                  <RouteCard
                    key={index}
                    route={route}
                  />
                ))}
              </div>
            </section>

            <section className="weather-section">
              <h2>Weather Intelligence</h2>

              <p>
                Monitor weather conditions along your journey.
              </p>

              <WeatherCard weather={weatherData} />
            </section>
          </>
        )}
      </main>
    </div>
  );
}

export default Dashboard;
