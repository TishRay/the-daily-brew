DROP TABLE IF EXISTS ratings;
DROP TABLE IF EXISTS teas;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
);

CREATE TABLE teas (
    tea_id SERIAL PRIMARY KEY,
    tea_name TEXT NOT NULL,
    day INTEGER NOT NULL CHECK (day BETWEEN 1 AND 25)
);

CREATE TABLE ratings (
    rating_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(user_id),
    tea_id INTEGER NOT NULL REFERENCES teas(tea_id),

    flavour NUMERIC(2,1) CHECK (
        flavour BETWEEN 0 AND 5
        AND MOD(flavour, 0.5) = 0
    ),

    smell NUMERIC(2,1) CHECK (
        smell BETWEEN 0 AND 5
        AND MOD(smell, 0.5) = 0
    ),

    strength NUMERIC(2,1) CHECK (
        strength BETWEEN 0 AND 5
        AND MOD(strength, 0.5) = 0
    ),

    overall NUMERIC(2,1) CHECK (
        overall BETWEEN 0 AND 5
        AND MOD(overall, 0.5) = 0
    ),

    comment TEXT,

    UNIQUE (user_id, tea_id)
);