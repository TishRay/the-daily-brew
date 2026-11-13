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


-- Test users
INSERT INTO users (username, password_hash)
VALUES
    ('test_user_1', 'placeholder_hash_1'),
    ('test_user_2', 'placeholder_hash_2');

-- Test teas
INSERT INTO teas (tea_name, day)
VALUES
    ('English Breakfast', 1),
    ('Peppermint', 2),
    ('Spiced Chai', 3),
    ('Christmas Blend', 25),
    ('Gingerbread', 25);

-- Test ratings
INSERT INTO ratings (
    user_id,
    tea_id,
    flavour,
    smell,
    strength,
    overall,
    comment
)
VALUES
    (1, 1, 4.5, 4.0, 3.5, 4.5, 'Lovely morning tea'),
    (2, 1, 3.0, 4.0, 3.5, 3.5, 'Nice but not my favourite'),
    (1, 2, 5.0, 4.5, 4.0, 5.0, 'Really refreshing'),
    (2, 3, 4.0, 5.0, 4.5, 4.0, 'Great spices');
