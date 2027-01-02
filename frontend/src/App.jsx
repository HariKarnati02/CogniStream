
import { useEffect, useState } from "react";
import {
  PieChart, Pie, Cell, Tooltip, Legend,
  BarChart, Bar, XAxis, YAxis, CartesianGrid,
  ResponsiveContainer
} from "recharts";
import "./App.css";

function App() {
  const [activities, setActivities] = useState([]);
  const [productivity, setProductivity] = useState({});
  const [focus, setFocus] = useState({});

  useEffect(() => {
    fetch("http://127.0.0.1:8000/activities")
      .then(res => res.json())
      .then(data => setActivities(data.activities));

    fetch("http://127.0.0.1:8000/productivity")
      .then(res => res.json())
      .then(data => setProductivity(data));

    fetch("http://127.0.0.1:8000/focus")
      .then(res => res.json())
      .then(data => setFocus(data));
  }, []);

  const activityData = Object.entries(
    activities.reduce((counts, item) => {
      counts[item.activity] = (counts[item.activity] || 0) + 1;
      return counts;
    }, {})
  ).map(([name, value]) => ({ name, value }));

  const sourceData = Object.entries(
    activities.reduce((counts, item) => {
      counts[item.source] = (counts[item.source] || 0) + 1;
      return counts;
    }, {})
  ).map(([name, total]) => ({ name, total }));

  const COLORS = [
    "#2563eb", "#10b981", "#8b5cf6",
    "#f59e0b", "#ef4444", "#06b6d4"
  ];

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

        <section className="charts">
          <div className="panel">
            <h2>Activity Distribution</h2>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={activityData}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  outerRadius={100}
                  label
                >
                  {activityData.map((entry, index) => (
                    <Cell
                      key={entry.name}
                      fill={COLORS[index % COLORS.length]}
                    />
                  ))}
                </Pie>
                <Tooltip />
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div className="panel">
            <h2>Source-wise Activities</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={sourceData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis allowDecimals={false} />
                <Tooltip />
                <Legend />
                <Bar dataKey="total" fill="#2563eb" />
              </BarChart>
            </ResponsiveContainer>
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
