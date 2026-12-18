CREATE TABLE IF NOT EXISTS evidence (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    evidence_id TEXT UNIQUE NOT NULL,
    original_filename TEXT NOT NULL,
    stored_filename TEXT NOT NULL,
    file_size INTEGER NOT NULL,
    upload_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE IF NOT EXISTS analysis_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    evidence_id TEXT NOT NULL,
    md5_hash TEXT NOT NULL,
    sha256_hash TEXT NOT NULL,
    detected_file_type TEXT,
    extension_mismatch INTEGER DEFAULT 0,
    metadata_json TEXT,
    analysis_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (evidence_id)
    REFERENCES evidence(evidence_id)
    ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS investigation_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    evidence_id TEXT NOT NULL,
    action TEXT NOT NULL,
    details TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (evidence_id)
    REFERENCES evidence(evidence_id)
    ON DELETE CASCADE
);


CREATE INDEX IF NOT EXISTS idx_analysis_evidence
ON analysis_results(evidence_id);


CREATE INDEX IF NOT EXISTS idx_history_evidence
ON investigation_history(evidence_id);