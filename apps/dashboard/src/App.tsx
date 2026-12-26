
import { useState } from "react";

type Page = "Overview" | "Sessions" | "Review" | "Settings";

export default function App() {
  const [activePage, setActivePage] = useState<Page>("Overview");

  const navigation: Page[] = [
    "Overview",
    "Sessions",
    "Review",
    "Settings",
  ];

  return (
    <div className="app-layout">

      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">B</div>
          <div>
            <h2>BreathMap</h2>
            <span>HEALTHCARE DASHBOARD</span>
          </div>
        </div>

        <div className="nav-label">WORKSPACE</div>

        <nav>
          {navigation.map((page) => (
            <button
              key={page}
              className={`nav-item ${
                activePage === page ? "active" : ""
              }`}
              onClick={() => setActivePage(page)}
            >
              <span className="nav-dot"></span>
              {page}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="status-indicator"></div>
          <div>
            <strong>Offline-first system</strong>
            <span>Sync availability optional</span>
          </div>
        </div>
      </aside>

      <main className="main-content">

        <header className="topbar">
          <div>
            <p className="eyebrow">BITWISE · KIIT HACKATHON 2027</p>
            <h1>{activePage}</h1>
          </div>

          <div className="topbar-right">
            <span className="prototype-badge">
              Prototype
            </span>
            <div className="avatar">BM</div>
          </div>
        </header>

        {activePage === "Overview" && (
          <>
            <section className="welcome-section">
              <div>
                <h2>Welcome to BreathMap</h2>
                <p>
                  Review permitted respiratory screening
                  session summaries in one place.
                </p>
              </div>
            </section>

            <section className="stats-grid">
              <div className="stat-card">
                <span>Total Sessions</span>
                <h2>—</h2>
                <p>Awaiting synchronised data</p>
              </div>

              <div className="stat-card">
                <span>Pending Reviews</span>
                <h2>—</h2>
                <p>Awaiting session data</p>
              </div>

              <div className="stat-card">
                <span>Recording Quality</span>
                <h2>—</h2>
                <p>No quality data available</p>
              </div>
            </section>

            <section className="content-card">
              <div className="section-heading">
                <div>
                  <h2>Recent Sessions</h2>
                  <p>Latest synchronised screening summaries</p>
                </div>

                <button
                  className="text-button"
                  onClick={() => setActivePage("Sessions")}
                >
                  View all →
                </button>
              </div>

              <div className="empty-state">
                <div className="empty-icon">◎</div>
                <h3>No sessions available</h3>
                <p>
                  Synchronised session summaries will
                  appear here when online sync is available.
                </p>
              </div>
            </section>
          </>
        )}

        {activePage === "Sessions" && (
          <section className="content-card">
            <div className="section-heading">
              <div>
                <h2>Screening Sessions</h2>
                <p>Permitted session summaries</p>
              </div>
            </div>

            <div className="empty-state">
              <div className="empty-icon">◎</div>
              <h3>No sessions found</h3>
              <p>
                Sessions will appear here after approved
                summaries are synchronised.
              </p>
            </div>
          </section>
        )}

        {activePage === "Review" && (
          <section className="content-card">
            <div className="section-heading">
              <div>
                <h2>Session Review</h2>
                <p>Review acoustic-pattern summaries</p>
              </div>
            </div>

            <div className="empty-state">
              <div className="empty-icon">◎</div>
              <h3>No session selected</h3>
              <p>
                Select an available session to view its
                recording quality and acoustic-pattern information.
              </p>
              <button
                className="primary-button"
                onClick={() => setActivePage("Sessions")}
              >
                Browse Sessions
              </button>
            </div>
          </section>
        )}

        {activePage === "Settings" && (
          <section className="content-card">
            <div className="section-heading">
              <div>
                <h2>Dashboard Information</h2>
                <p>BreathMap prototype configuration</p>
              </div>
            </div>

            <div className="settings-row">
              <span>Application</span>
              <strong>BreathMap</strong>
            </div>

            <div className="settings-row">
              <span>Schema Version</span>
              <strong>1.0.0</strong>
            </div>

            <div className="settings-row">
              <span>Dashboard Version</span>
              <strong>0.1.0</strong>
            </div>

            <div className="settings-row">
              <span>Data Synchronisation</span>
              <strong>Not connected</strong>
            </div>
          </section>
        )}

        <footer className="disclaimer">
          <strong>Important:</strong> BreathMap is an experimental
          acoustic-pattern screening-support prototype.
          It does not provide medical diagnoses or treatment advice.
        </footer>

      </main>
    </div>
  );
}
