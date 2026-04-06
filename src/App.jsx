import { useEffect, useState } from "react";

function App() {
  const [hosts, setHosts] = useState([]);
  const [newHosts, setNewHosts] = useState([]);
  const [removedHosts, setRemovedHosts] = useState([]);

  useEffect(() => {
    const ws = new WebSocket("ws://127.0.0.1:8000/ws");

    ws.onopen = () => {
      console.log("Connected to WebSocket");
    };

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);

      setHosts(data.hosts || []);
      setNewHosts(data.new || []);
      setRemovedHosts(data.removed || []);
    };

    ws.onerror = (err) => {
      console.log("WebSocket error:", err);
    };

    return () => ws.close();
  }, []);

  return (
    <div style={{
      background: "#0f172a",
      color: "white",
      minHeight: "100vh",
      padding: "20px",
      fontFamily: "Arial"
    }}>
      <h1>🌐 Network Scanner Dashboard</h1>

      <h2>🟢 Active Devices</h2>
      {hosts.length === 0 ? (
        <p>No devices found</p>
      ) : (
        hosts.map((host, index) => (
          <div key={index} style={{
            border: "1px solid #334155",
            padding: "10px",
            margin: "5px",
            borderRadius: "8px"
          }}>
            <strong>{host.ip}</strong> — {host.status}
          </div>
        ))
      )}

      <h2>🆕 New Devices</h2>
      {newHosts.map((ip, index) => (
        <div key={index} style={{ color: "#22c55e" }}>
          {ip}
        </div>
      ))}

      <h2>❌ Removed Devices</h2>
      {removedHosts.map((ip, index) => (
        <div key={index} style={{ color: "#ef4444" }}>
          {ip}
        </div>
      ))}
    </div>
  );
}

export default App;