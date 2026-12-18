import { LayoutDashboard, Map, Cloud, Settings, Truck } from "lucide-react";
import "./Sidebar.css";

function Sidebar() {
  return (
    <aside className="sidebar">
      <h2><Truck /> RouteWise</h2>
      <p className="sidebar-label">MAIN MENU</p>

      <nav>
        <a className="active"><LayoutDashboard /> Dashboard</a>
        <a><Map /> Route Planning</a>
        <a><Cloud /> Weather Monitor</a>
        <a><Settings /> Settings</a>
      </nav>

      <div className="sidebar-footer">Smart Logistics Platform</div>
    </aside>
  );
}

export default Sidebar;