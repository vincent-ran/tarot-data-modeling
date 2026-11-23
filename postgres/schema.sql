-- ==========================================
-- tarot-data-modeling
-- PostgreSQL Schema
-- ==========================================

-- ==========================================
-- SPREAD
-- ==========================================

CREATE TABLE spread (
    spread_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    spread_name VARCHAR(100) NOT NULL,
    spread_description TEXT
);

-- ==========================================
-- READING
-- ==========================================

CREATE TABLE reading (
    reading_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    reading_date DATE NOT NULL,

    title VARCHAR(255),

    overall_notes TEXT,

    spread_id INTEGER,

    CONSTRAINT fk_reading_spread
        FOREIGN KEY (spread_id)
        REFERENCES spread(spread_id)
        ON DELETE SET NULL
);

-- ==========================================
-- SPREAD POSITION
-- ==========================================

CREATE TABLE spread_position (
    spread_position_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    spread_id INTEGER NOT NULL,

    position_name VARCHAR(100) NOT NULL,

    position_order INTEGER NOT NULL,

    default_question VARCHAR(500),

    CONSTRAINT fk_spread_position_spread
        FOREIGN KEY (spread_id)
        REFERENCES spread(spread_id)
        ON DELETE CASCADE,

    CONSTRAINT chk_spread_position_order
        CHECK (position_order > 0),

    CONSTRAINT uq_spread_position_order
        UNIQUE (spread_id, position_order)
);

-- ==========================================
-- READING POSITION
-- ==========================================

CREATE TABLE reading_position (
    reading_position_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    reading_id INTEGER NOT NULL,

    spread_position_id INTEGER,

    custom_question VARCHAR(500),

    position_order INTEGER NOT NULL,

    CONSTRAINT fk_reading_position_reading
        FOREIGN KEY (reading_id)
        REFERENCES reading(reading_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_reading_position_spread_position
        FOREIGN KEY (spread_position_id)
        REFERENCES spread_position(spread_position_id)
        ON DELETE SET NULL,

    CONSTRAINT chk_reading_position_order
        CHECK (position_order > 0),

    CONSTRAINT uq_reading_position_order
        UNIQUE (reading_id, position_order)
);

-- ==========================================
-- DECK
-- ==========================================

CREATE TABLE deck (
    deck_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    deck_name VARCHAR(150) NOT NULL UNIQUE
);

-- ==========================================
-- READING DECK
-- ==========================================

CREATE TABLE reading_deck (
    reading_id INTEGER NOT NULL,

    deck_id INTEGER NOT NULL,

    PRIMARY KEY (reading_id, deck_id),

    CONSTRAINT fk_reading_deck_reading
        FOREIGN KEY (reading_id)
        REFERENCES reading(reading_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_reading_deck_deck
        FOREIGN KEY (deck_id)
        REFERENCES deck(deck_id)
        ON DELETE RESTRICT
);

-- ==========================================
-- CARD
-- ==========================================

CREATE TABLE card (
    card_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    card_name VARCHAR(150) NOT NULL,

    arcana_type VARCHAR(5) NOT NULL,

    suit VARCHAR(20),

    card_number INTEGER NOT NULL,

    CONSTRAINT chk_arcana_type
        CHECK (
            arcana_type IN ('Major', 'Minor')
        ),

    CONSTRAINT chk_suit
        CHECK (
            suit IS NULL OR
            suit IN (
                'Wands',
                'Cups',
                'Swords',
                'Pentacles'
            )
        ),

    CONSTRAINT chk_arcana_suit
        CHECK (
            (arcana_type = 'Major' AND suit IS NULL)
            OR
            (arcana_type = 'Minor' AND suit IS NOT NULL)
        ),

    CONSTRAINT chk_card_number
        CHECK (card_number >= 0)
);

-- ==========================================
-- CARD DRAW
-- ==========================================

CREATE TABLE card_draw (
    draw_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    reading_position_id INTEGER NOT NULL,

    card_id INTEGER NOT NULL,

    deck_id INTEGER NOT NULL,

    orientation VARCHAR(10),

    interpretation_notes TEXT,

    draw_order INTEGER NOT NULL,

    CONSTRAINT fk_card_draw_reading_position
        FOREIGN KEY (reading_position_id)
        REFERENCES reading_position(reading_position_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_card_draw_card
        FOREIGN KEY (card_id)
        REFERENCES card(card_id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_card_draw_deck
        FOREIGN KEY (deck_id)
        REFERENCES deck(deck_id)
        ON DELETE RESTRICT,

    CONSTRAINT chk_orientation
        CHECK (
            orientation IS NULL OR
            orientation IN (
                'Upright',
                'Reversed'
            )
        ),

    CONSTRAINT chk_draw_order
        CHECK (draw_order > 0),

    CONSTRAINT uq_draw_order
        UNIQUE (
            reading_position_id,
            draw_order
        )
);

-- ==========================================
-- INDEXES
-- ==========================================

CREATE INDEX idx_reading_date
ON reading(reading_date);

CREATE INDEX idx_card_name
ON card(card_name);

CREATE INDEX idx_card_draw_card
ON card_draw(card_id);

CREATE INDEX idx_card_draw_reading_position
ON card_draw(reading_position_id);

CREATE INDEX idx_card_draw_orientation
ON card_draw(orientation);

CREATE INDEX idx_card_draw_deck
ON card_draw(deck_id);

CREATE INDEX idx_reading_position_reading
ON reading_position(reading_id);

CREATE INDEX idx_reading_deck_deck
ON reading_deck(deck_id);

CREATE INDEX idx_reading_deck_reading
ON reading_deck(reading_id);

-- ==========================================
-- DERIVED CARD CATEGORY VIEW
-- ==========================================

CREATE VIEW card_category_view AS
SELECT
    card_id,
    card_name,
    arcana_type,
    suit,
    card_number,

    CASE
        WHEN arcana_type = 'Major'
            THEN 'Major'

        WHEN card_number BETWEEN 1 AND 10
            THEN 'Minor Numbered'

        ELSE 'Court'
    END AS card_category

FROM card;