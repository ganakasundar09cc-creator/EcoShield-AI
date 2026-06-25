EcoShield AI — Real-time Dashboard

This workspace contains a simple Flask + Socket.IO server that streams simulated network traffic to the frontend in real time.

Quick start

1. Create a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Start the server:

```powershell
python server.py
```

4. Open a browser at http://localhost:5000 to use the realtime dashboard (`index.html`).

Notes
- The server exposes Socket.IO events:
  - `start_sim` — start emitting simulated records
  - `stop_sim` — stop emitting records
  - `record` — emitted by server for each generated record (payload includes `Timestamp`, `SourceIP`, `PacketSize`, `RequestCount`, `anomaly`)

- You can also load a `network_logs.csv` file from the dashboard UI to analyze historical data locally.
