CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS calculations (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    expression VARCHAR(100) NOT NULL,
    result NUMERIC(18, 6) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (username, email) VALUES
    ('daniela', 'dpavon42@gmail.com'),
    ('alex_dev', 'alex@example.com')
ON CONFLICT (username) DO NOTHING;

INSERT INTO calculations (user_id, expression, result)
SELECT u.id, v.expression, v.result
FROM (
    VALUES
        ('daniela', '12 + 8', 20.000000),
        ('daniela', '45 / 5', 9.000000),
        ('alex_dev', '7 * 6', 42.000000)
) AS v(username, expression, result)
JOIN users u ON u.username = v.username;

SELECT
    c.id AS calculation_id,
    u.username,
    u.email,
    c.expression,
    c.result,
    c.created_at
FROM calculations c
JOIN users u ON c.user_id = u.id
ORDER BY c.id;

UPDATE calculations
SET result = 10.000000
WHERE expression = '45 / 5'
RETURNING *;

DELETE FROM calculations
WHERE expression = '7 * 6'
RETURNING *;

SELECT id, user_id, expression, result, created_at
FROM calculations
ORDER BY id;