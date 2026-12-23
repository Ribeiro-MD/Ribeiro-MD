CREATE TABLE IF NOT EXISTS visitas (id INTEGER PRIMARY KEY CHECK (id = 1), total INTEGER NOT NULL);
-- 2985 era o número do komarev quando deixou de contar (23/12/2026)
INSERT OR IGNORE INTO visitas VALUES (1, 2985);
