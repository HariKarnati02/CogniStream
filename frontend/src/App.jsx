
import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [activities, setActivities] = useState([]);
  const [productivity, setProductivity] = useState({});
  const [focus, setFocus] = useState({});

  useEffect(() => {
    fetch("http://127.0.0.1:8000/activities")
      .then((res) => res.json())
      .then((data) => setActivities(data.activities));

    fetch("http://127.0.0.1:8000/productivity")
      .then((res) => res.json())
      .then((data) => setProductivity(data));

    fetch("http://127.0.0.1:8000/focus")
      .then((res) => res.json())
      .then((data) => setFocus(data));
  }, []);

  return (
    <div className="layout">
      <aside className="sidebar">
        <h2>🥑 CogniStream</h2>
        <p className="active">▣ Dashboard</p>
        <p>◈ Activities</p>
        <p>◉ Productivity</p>
        <p>◎ Focus Analysis</p>
      </aside>

      <main className="main">
        <header>
          <div>
            <h1>Developer Analytics</h1>
            <p>Monitor your coding activity and productivity</p>
          </div>
          <span>Hari's Workspace</span>
        </header>

        <section className="cards">
          <div className="card blue">
            <h3>Total Activities</h3>
            <h1>{activities.length}</h1>
            <p>Developer records</p>
          </div>

          <div className="card green">
            <h3>Productivity Records</h3>
            <h1>{productivity.total_focus_records ?? 0}</h1>
            <p>Focus activity records</p>
          </div>

          <div className="card purple">
            <h3>Focus Records</h3>
            <h1>{focus.total_focus_records ?? 0}</h1>
            <p>Focus activity records</p>
          </div>
        </section>

        <section className="panel">
          <h2>Developer Activities</h2>
          {activities.map((item, index) => (
            <p key={index}>
              {item.source} — {item.activity} — {item.timestamp}
            </p>
          ))}
        </section>
      </main>
    </div>
  );
}

export default App;
