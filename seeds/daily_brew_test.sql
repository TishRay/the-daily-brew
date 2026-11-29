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
    day INTEGER NOT NULL CHECK (day BETWEEN 1 AND 25),
    is_limited_edition BOOLEAN,
    description TEXT,
    tea_type TEXT,
    contains_caffeine BOOLEAN,
    brew_time TEXT,
    temperature INTEGER,
    brew_time_without_milk TEXT,
    milk TEXT,
    ingredients TEXT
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

-- Actual teas
INSERT INTO teas (
    day,
    tea_name,
    is_limited_edition,
    description,
    tea_type,
    contains_caffeine,
    brew_time,
    temperature,
    brew_time_without_milk,
    milk,
    ingredients
) VALUES
(1, 'Hazelnut Praline', TRUE, 'The most luxurious of Christmas treats!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Sri Lankan Black Tea, Cocoa Nibs, Cocoa Shells, Fenugreek, Natural Flavouring'),

(2, 'Snowball', TRUE, 'Festive chocolate & coconut goodness!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Sri Lankan Black Tea, Cocoa Shells, Cocoa Nibs, Desiccated Coconut, Cornflowers, Natural Flavouring'),

(3, 'Starry Night', FALSE, 'A taste of the night sky!', 'Herbal Infusion', FALSE, '4+ mins', NULL, NULL, 'Without', 'Apple Pieces, Rosehip, Hibiscus, Orange Peel, Eucalyptus, Elderberries, Lavender, Mallow Flowers, Sunflower Petals, Cornflowers, Natural Flavouring'),

(4, 'Mince Pie', TRUE, 'Warm & lightly spiced Christmas treat!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Sri Lankan Black Tea, Cinnamon, Orange Peel, Cornflowers, Natural Flavouring'),

(5, 'Chocolate Digestives', FALSE, 'Chocolate biscuit deliciousness!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Sri Lankan Black Tea, Cocoa Shells, Fenugreek, Cocoa Nibs, Liquorice, Natural Flavouring'),

(6, 'Gingerbread Chai', FALSE, 'Award winning chai spiced gingerbread!', 'Rooibos', FALSE, '4+ mins', NULL, NULL, 'With or without', 'Rooibos, Ginger, Cardamom Seeds, Cinnamon, Mallow Blossoms, Flavour, Natural Flavour'),

(7, 'Earl Grey Creme', FALSE, 'Creamy & Fragrant Earl Grey!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Sri Lankan Black Tea, Cornflowers, Natural Flavouring'),

(8, 'Apple Strudel', FALSE, 'Comforting apple & cinnamon treat!', 'Rooibos', FALSE, '4+ mins', NULL, NULL, 'With or without', 'Rooibos, Cinnamon, Apple Pieces, Freeze-dried Apple, Rosehip, Hibiscus, Orange Peel, Vanilla Pieces, Natural Flavouring'),

(9, 'Mulled Cider', TRUE, 'Winter warming sweet spiced apple!', 'Fruit Infusion', FALSE, '4+ mins', NULL, NULL, 'Without', 'Apple Pieces, Ginger, Rosehip, Hibiscus, Cinnamon, Cloves, Lemon Peel, Natural Flavouring'),

(10, 'Red Velvet', TRUE, 'Decadent chocolate & beetroot cake!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Sri Lankan Black Tea, Beetroot, Cocoa Shells, Cornflowers, Calendula Petals, Natural Flavouring'),

(11, 'Morning Kick', FALSE, 'Energizing lemon & ginger zing!', 'Yerba Mate', TRUE, '4+ mins', NULL, NULL, 'Without', 'Lemongrass, Yerba mate, Ginger, Lemon Peel, Lemon Verbena, Marigold Petals'),

(12, 'Jasmine Poached Pears', FALSE, 'Jasmine Sencha with fruity pear!', 'Green Tea', TRUE, '3 mins', 80, NULL, 'Without', 'Chinese Sencha Green Tea, Pear Pieces, Jasmine Blossom, Natural Flavouring'),

(13, 'Magical Christmas Market', TRUE, 'Deep, aromatic scents of caramel, smoke & spice!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Kenyan Black Tea, Sweet Blackberry Leaves, Cinnamon, Coffee Beans, Flavour, Cloves, Cassia Bark'),

(14, 'Buttermint', FALSE, 'Sip, sip Murray!', 'Herbal Infusion', FALSE, '4+ mins', NULL, NULL, 'Without', 'Peppermint, Apple Pieces, Rosehip, Fenugreek, Natural Flavouring'),

(15, 'Moominhouse Cosy Comforts', TRUE, 'The sweet scent of freshly baked cinnamon rolls!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Black Tea, Sweet Blackberry Leaves, Cinnamon, Flavour, Cloves, Cassia Bark, Natural Flavouring'),

(16, 'Butter Toffee Popcorn', FALSE, 'The all time best movie night treat!', 'Rooibos', FALSE, '4+ mins', NULL, NULL, 'With or without', 'Rooibos, Toasted Rice, Fenugreek, Puffed Quinoa, Sunflower Petals, Natural Flavouring'),

(17, 'Creme Brulee', FALSE, 'Creamy vanilla with a rich, toasty twist!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Indian Assam Black Tea, Sri Lankan Black Tea, Kenyan Black Tea, Calendula Petals, Natural Flavouring'),

(18, 'Blackberries & Cream Oolong', FALSE, 'Smooth & sweet with the tang of blackberries!', 'Oolong Tea', TRUE, '3 mins', 80, NULL, 'Without', 'Chinese Milk Oolong, Hibiscus, Apple Pieces, Rosehip, Freeze-dried Blackberry, Cornflowers, Natural Flavouring'),

(19, 'Classic Chai', FALSE, 'Traditional deep & rich spiced chai!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Assam Black Tea, Rwandan Black Tea, Cardamom, Ginger, Cinnamon, Star Anise, Fennel Seeds, Natural Flavouring, Black Pepper, Cloves, Coriander Seeds'),

(20, 'Limoncello', TRUE, 'Festive zesty green rooibos!', 'Rooibos', FALSE, '4+ mins', NULL, NULL, 'With or without', 'Green Rooibos, Apple Pieces, Lemongrass, Orange Peel, Blackberry Leaves, Natural Flavouring, Safflower Petals, Marigold Petals'),

(21, 'Pistachio Chocolate Truffle', FALSE, 'An indulgent tea treat, just for you!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Assam Black Tea, Rwandan Black Tea, Apple Pieces, Rwandan Green Tea, Natural Flavouring, Marigold Blossoms, Rose Petals'),

(22, 'London Fog', FALSE, 'Creamy & aromatic Earl Grey!', 'Black Tea', TRUE, '4+ mins', NULL, '2-3 mins', 'With or without', 'Sri Lankan Black Tea, Red Peppercorns, Jasmine Blossom, Cornflowers, Natural Flavouring'),

(23, 'Jam Roly Poly', TRUE, 'Sweet, comforting & nostalgic!', 'Green Tea', TRUE, '3 mins', 80, NULL, 'Without', 'Green Tea, Hibiscus, Sweet Blackberry Leaves, Red Currants, Raspberry Fruit Granulate, Flavouring, Mulberries, Natural Flavouring, Cornflower Blossoms'),

(24, 'Swiss White Chocolate', TRUE, 'The perfect hot choc cuppa!', 'Rooibos', FALSE, '4+ mins', NULL, NULL, 'With or without', 'Rooibos, Cacao Bean, Cornflower Petals, Calendula Petals, Natural Flavouring'),

(25, 'Festive Chai', NULL, 'A caffeine-free pink chai for cosy Christmas nights!', 'Herbal Infusion', NULL, '4+ mins', NULL, NULL, 'Without', 'Apple, Hibiscus, Rosehip, Cinnamon, Orange Pieces, Lemongrass Root, Star Anise, Cloves, Ginger, Cardamom, Black Pepper, White Pepper, Nutmeg'),

(25, 'Luxury Quince', NULL, 'Rich & fragrant quince with creamy notes!', 'Black Tea', NULL, '4 mins', 100, NULL, 'With or without', 'Sri Lankan Black Tea, Indian Assam Black Tea, Chinese Yunnan Black Tea, Apple Pieces (Roasted), Flavouring, Sour Cherries, Blackberry Leaves, Freeze-Dried Cranberry, Natural Flavouring, Cornflower Petals'),

(25, 'Danish Pastry', NULL, 'The perfect holiday brunch spread!', 'Herbal Infusion', NULL, '4+ mins', NULL, NULL, 'Without', 'Apple Pieces, Carrot Pieces, Hibiscus, Cinnamon, Pomegranate Peel, Beetroot Pieces, Cardamom, Sea Buckthorn, Pumpkin Pieces, Natural Flavouring'),

(25, 'Amaretto Stollen', NULL, 'A tea twist on the traditional German festive treat!', 'Black Tea', NULL, '4 mins', 100, NULL, 'With or without', 'Sri Lankan Black Tea, Indian Assam Black Tea, Chinese Yunnan Black Tea, Flavour, Cinnamon Pieces, Rose Flower Petals'),

(25, 'Cosy Log Cabin', NULL, 'A restful retreat with woodsmoke & berries!', 'Black Tea', NULL, '4 mins', 100, NULL, 'With or without', 'Sri Lankan Black Tea, Spruce Sprouts, Chinese Lapsang Souchong Black Tea, Strawberry Pieces, Red Currants, Flavouring, Natural Flavouring');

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
