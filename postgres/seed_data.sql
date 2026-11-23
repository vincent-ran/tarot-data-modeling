-- ==========================================
-- tarot-data-modeling
-- Seed Data
-- ==========================================

-- ==========================================
-- DECKS
-- ==========================================

INSERT INTO deck ...

-- ==========================================
-- SPREADS
-- ==========================================

INSERT INTO spread ...

-- ==========================================
-- SPREAD POSITIONS
-- ==========================================

INSERT INTO spread_position ...

-- ==========================================
-- CARDS
-- ==========================================

INSERT INTO card (card_name, arcana_type, suit, card_number) VALUES

-- Major Arcana
('The Fool', 'Major', NULL, 0),
('The Magician', 'Major', NULL, 1),
('The High Priestess', 'Major', NULL, 2),
('The Empress', 'Major', NULL, 3),
('The Emperor', 'Major', NULL, 4),
('The Hierophant', 'Major', NULL, 5),
('The Lovers', 'Major', NULL, 6),
('The Chariot', 'Major', NULL, 7),
('Strength', 'Major', NULL, 8),
('The Hermit', 'Major', NULL, 9),
('Wheel of Fortune', 'Major', NULL, 10),
('Justice', 'Major', NULL, 11),
('The Hanged Man', 'Major', NULL, 12),
('Death', 'Major', NULL, 13),
('Temperance', 'Major', NULL, 14),
('The Devil', 'Major', NULL, 15),
('The Tower', 'Major', NULL, 16),
('The Star', 'Major', NULL, 17),
('The Moon', 'Major', NULL, 18),
('The Sun', 'Major', NULL, 19),
('Judgement', 'Major', NULL, 20),
('The World', 'Major', NULL, 21),

-- Cups
('Ace of Cups', 'Minor', 'Cups', 1),
('Two of Cups', 'Minor', 'Cups', 2),
('Three of Cups', 'Minor', 'Cups', 3),
('Four of Cups', 'Minor', 'Cups', 4),
('Five of Cups', 'Minor', 'Cups', 5),
('Six of Cups', 'Minor', 'Cups', 6),
('Seven of Cups', 'Minor', 'Cups', 7),
('Eight of Cups', 'Minor', 'Cups', 8),
('Nine of Cups', 'Minor', 'Cups', 9),
('Ten of Cups', 'Minor', 'Cups', 10),
('Page of Cups', 'Minor', 'Cups', 11),
('Knight of Cups', 'Minor', 'Cups', 12),
('Queen of Cups', 'Minor', 'Cups', 13),
('King of Cups', 'Minor', 'Cups', 14),

-- Wands
('Ace of Wands', 'Minor', 'Wands', 1),
('Two of Wands', 'Minor', 'Wands', 2),
('Three of Wands', 'Minor', 'Wands', 3),
('Four of Wands', 'Minor', 'Wands', 4),
('Five of Wands', 'Minor', 'Wands', 5),
('Six of Wands', 'Minor', 'Wands', 6),
('Seven of Wands', 'Minor', 'Wands', 7),
('Eight of Wands', 'Minor', 'Wands', 8),
('Nine of Wands', 'Minor', 'Wands', 9),
('Ten of Wands', 'Minor', 'Wands', 10),
('Page of Wands', 'Minor', 'Wands', 11),
('Knight of Wands', 'Minor', 'Wands', 12),
('Queen of Wands', 'Minor', 'Wands', 13),
('King of Wands', 'Minor', 'Wands', 14),

-- Swords
('Ace of Swords', 'Minor', 'Swords', 1),
('Two of Swords', 'Minor', 'Swords', 2),
('Three of Swords', 'Minor', 'Swords', 3),
('Four of Swords', 'Minor', 'Swords', 4),
('Five of Swords', 'Minor', 'Swords', 5),
('Six of Swords', 'Minor', 'Swords', 6),
('Seven of Swords', 'Minor', 'Swords', 7),
('Eight of Swords', 'Minor', 'Swords', 8),
('Nine of Swords', 'Minor', 'Swords', 9),
('Ten of Swords', 'Minor', 'Swords', 10),
('Page of Swords', 'Minor', 'Swords', 11),
('Knight of Swords', 'Minor', 'Swords', 12),
('Queen of Swords', 'Minor', 'Swords', 13),
('King of Swords', 'Minor', 'Swords', 14),

-- Pentacles
('Ace of Pentacles', 'Minor', 'Pentacles', 1),
('Two of Pentacles', 'Minor', 'Pentacles', 2),
('Three of Pentacles', 'Minor', 'Pentacles', 3),
('Four of Pentacles', 'Minor', 'Pentacles', 4),
('Five of Pentacles', 'Minor', 'Pentacles', 5),
('Six of Pentacles', 'Minor', 'Pentacles', 6),
('Seven of Pentacles', 'Minor', 'Pentacles', 7),
('Eight of Pentacles', 'Minor', 'Pentacles', 8),
('Nine of Pentacles', 'Minor', 'Pentacles', 9),
('Ten of Pentacles', 'Minor', 'Pentacles', 10),
('Page of Pentacles', 'Minor', 'Pentacles', 11),
('Knight of Pentacles', 'Minor', 'Pentacles', 12),
('Queen of Pentacles', 'Minor', 'Pentacles', 13),
('King of Pentacles', 'Minor', 'Pentacles', 14);

-- ==========================================
-- READINGS
-- ==========================================

INSERT INTO reading ...

-- ==========================================
-- READING DECKS
-- ==========================================

INSERT INTO reading_deck ...

-- ==========================================
-- READING POSITIONS
-- ==========================================

INSERT INTO reading_position ...

-- ==========================================
-- CARD DRAWS
-- ==========================================

INSERT INTO card_draw ...

