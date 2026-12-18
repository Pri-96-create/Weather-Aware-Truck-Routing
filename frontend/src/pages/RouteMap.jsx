import { useEffect } from "react";
import { MapContainer, TileLayer, useMap } from "react-leaflet";

function MapFix() {
  const map = useMap();

  useEffect(() => {
    const timer = setTimeout(() => {
      map.invalidateSize(true);
      map.setView([11.0168, 76.9558], 7);
    }, 1000);

    return () => clearTimeout(timer);
  }, [map]);

  return null;
}

function RouteMap() {
  return (
    <MapContainer
      center={[11.0168, 76.9558]}
      zoom={7}
      style={{ height: "400px", width: "100%" }}
      scrollWheelZoom
    >
      <MapFix />
      <TileLayer
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        attribution="&copy; OpenStreetMap contributors"
      />
    </MapContainer>
  );
}

export default RouteMap;