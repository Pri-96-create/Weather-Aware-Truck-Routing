import { Bell, UserCircle } from "lucide-react";
import "./Header.css";

function Header() {
  return (
    <header className="top-header">
      <div>
        <h3>Dashboard Overview</h3>
        <p>Monitor routes, weather and transportation safety.</p>
      </div>

      <div className="header-profile">
        <Bell size={20} />
        <UserCircle size={30} />
        <span>Admin</span>
      </div>
    </header>
  );
}

export default Header;