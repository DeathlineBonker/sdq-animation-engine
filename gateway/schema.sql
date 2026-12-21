CREATE TABLE IF NOT EXISTS runs (
  correlation_id TEXT PRIMARY KEY,
  video TEXT, job TEXT, status TEXT, conclusion TEXT,
  run_url TEXT, created_at TEXT, updated_at TEXT
);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  kind TEXT, payload TEXT, created_at TEXT
);
