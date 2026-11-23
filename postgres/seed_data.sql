-- ==========================================
-- tarot-data-modeling
-- Sample Data
-- ==========================================

-- ==========================================
-- DECKS
-- ==========================================

INSERT INTO deck (deck_name) VALUES
('Fantasy Tarot A'),
('Fantasy Tarot B'),
('Fantasy Tarot C'),
('Fantasy Tarot D');

-- ==========================================
-- SPREADS
-- ==========================================

INSERT INTO spread (
    spread_name,
    spread_description
)
VALUES
(
    'Three Card Spread',
    'Past, Present, Future'
),
(
    'Celtic Cross',
    'General decision and insight spread'
),
(
    'Seven-Card Horseshoe',
    'Context, influences, advice, and outcome'
);

-- ==========================================
-- SPREAD POSITIONS
-- ==========================================

-- Three Card Spread

INSERT INTO spread_position (
    spread_id,
    position_name,
    position_order,
    default_question
)
VALUES
(1, 'Past',    1, NULL),
(1, 'Present', 2, NULL),
(1, 'Future',  3, NULL);

-- Celtic Cross

INSERT INTO spread_position (
    spread_id,
    position_name,
    position_order,
    default_question
)
VALUES
(2, 'Present', 1, NULL),
(2, 'Challenge', 2, NULL),
(2, 'Past', 3, NULL),
(2, 'Future', 4, NULL),
(2, 'Conscious / Goal', 5, NULL),
(2, 'Subconscious / Foundation', 6, NULL),
(2, 'Self / Advice', 7, NULL),
(2, 'External Influences', 8, NULL),
(2, 'Hopes and Fears', 9, NULL),
(2, 'Outcome', 10, NULL);

-- Seven-Card Horseshoe

INSERT INTO spread_position (
    spread_id,
    position_name,
    position_order,
    default_question
)
VALUES
(3, 'Past', 1, NULL),
(3, 'Present', 2, NULL),
(3, 'Near Future', 3, NULL),
(3, 'The Querent / Center', 4, NULL),
(3, 'External Influences', 5, NULL),
(3, 'Obstacles or Advice', 6, NULL),
(3, 'Outcome', 7, NULL);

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

INSERT INTO reading (
    reading_date,
    title,
    overall_notes,
    spread_id
)
VALUES
(
    '2026-05-30',
    'Career Reflection',
    'The reading suggests correcting imbalance, approaching situations with emotional openness and intuition, and working collaboratively toward future success.',
    1
),
(
    '2026-05-29',
    'Creative Project Evaluation',
    'The project appears achievable if approached with a practical mindset. Progress should focus on learning, experimentation, and iteration rather than perfection.',
    NULL
),
(
    '2024-07-29',
    'Personal Wellness Reflection',
    'The reading reflects optimism, fluctuating motivation, and a period of personal transition. Growth depends on intentional action and adapting to change.',
    NULL
),
(
    '2026-03-15',
    'Guidance Reflection',
    'The reading emphasizes gratitude, creativity, communication, stability, and intentional effort toward future growth.',
    NULL
),
(
    '2024-02-22',
    NULL,
    'Balance exists between highs and lows. Current conflict serves a purpose, and perseverance through steady work supports future progress.',
    NULL
),
(
    '2026-05-29',
    'Positive Qualities Reflection',
    'The reading emphasizes responsibility, commitment, adaptability, opportunity, and recognizing personal strengths. Growth is supported through balance, discipline, and continued development.',
    NULL
),
(
    '2026-11-22',
    'Life Transition Reflection',
    'One set of cards reflects a major life transition and movement into a new phase. The second set reflects uncertainty surrounding an important interpersonal situation and future direction. The Devil as a clarifier highlights attachment to the outcome and the importance of maintaining perspective.',
    1
);

-- ==========================================
-- READING DECKS
-- ==========================================

INSERT INTO reading_deck (
    reading_id,
    deck_id
)
VALUES
(1, 2),
(2, 2),
(3, 1),
(4, 2),
(5, 1),
(6, 2),

-- Multi-deck reading
(7, 2),
(7, 3);

-- ==========================================
-- READING POSITIONS
-- ==========================================

INSERT INTO reading_position (
    reading_id,
    spread_position_id,
    custom_question,
    position_order
)
VALUES

-- Reading 1

(1, 1, NULL, 1),
(1, 2, NULL, 2),
(1, 3, NULL, 3),

-- Reading 2

(
    2,
    NULL,
    'Is this creative project realistic to pursue at this time?',
    1
),

(
    2,
    NULL,
    'What approach should be taken to move this goal forward?',
    2
),

-- Reading 3

(
    3,
    NULL,
    'How am I approaching new opportunities?',
    1
),

(
    3,
    NULL,
    'How is my current level of personal motivation?',
    2
),

(
    3,
    NULL,
    'How am I adapting to change?',
    3
),

-- Reading 4

(
    4,
    NULL,
    'What should I pay attention to right now?',
    1
),

(
    4,
    NULL,
    'Why is this important?',
    2
),

(
    4,
    NULL,
    'How should I act on this information?',
    3
),

-- Reading 5

(5, NULL, NULL, 1),
(5, NULL, NULL, 2),
(5, NULL, NULL, 3),

-- Reading 6

(
    6,
    NULL,
    'What strengths stand out?',
    1
),

(
    6,
    NULL,
    'What abilities should I trust?',
    2
),

(
    6,
    NULL,
    'What qualities leave a positive impression on others?',
    3
),

(
    6,
    NULL,
    'What area of growth should I focus on?',
    4
),

-- Reading 7

(7, 1, NULL, 1),
(7, 2, NULL, 2),
(7, 3, NULL, 3),

(
    7,
    NULL,
    'Clarifier',
    4
);

-- ==========================================
-- CARD DRAWS
-- ==========================================

INSERT INTO card_draw (
    reading_position_id,
    card_id,
    deck_id,
    orientation,
    interpretation_notes,
    draw_order
)
VALUES

-- ==========================================
-- Reading 1
-- ==========================================

(1, 15, 2, 'Reversed',
 'Warning of imbalance; signal of concern.',
 1),

(2, 33, 2, 'Upright',
 'Remain open to new ideas and emotional honesty.',
 1),

(2, 36, 2, 'Reversed',
 'Trust intuition and avoid being overly influenced by others.',
 2),

(3, 67, 2, 'Upright',
 'Teamwork and cooperation contribute to success and shared achievement.',
 1),

-- ==========================================
-- Reading 2
-- ==========================================

(4, 72, 2, 'Reversed',
 'The goal is realistic, but perfectionism may become an obstacle.',
 1),

(5, 20, 2, 'Upright',
 'Maintain optimism and continue learning.',
 1),

(5, 38, 2, 'Upright',
 'Explore possibilities and plan ahead.',
 2),

(5, 39, 2, 'Upright',
 'Pursue creativity and future growth.',
 3),

-- ==========================================
-- Reading 3
-- ==========================================

(6, 1, 1, 'Upright',
 NULL,
 1),

(7, 38, 1, 'Reversed',
 NULL,
 1),

(8, 56, 1, 'Upright',
 NULL,
 1),

-- ==========================================
-- Reading 4
-- ==========================================

(9, 31, 2, NULL,
 NULL,
 1),

(10, 63, 2, NULL,
 NULL,
 1),

(11, 40, 2, NULL,
 NULL,
 1),

-- ==========================================
-- Reading 5
-- ==========================================

(12, 11, 1, NULL,
 NULL,
 1),

(13, 55, 1, NULL,
 NULL,
 1),

(14, 76, 1, NULL,
 NULL,
 1),

-- ==========================================
-- Reading 6
-- ==========================================

(15, 46, 2, 'Upright',
 'Takes responsibility seriously and follows through on commitments.',
 1),

(16, 7, 2, 'Reversed',
 'Capacity for commitment and devotion.',
 1),

(17, 8, 2, 'Upright',
 'Levelheadedness and responsibility.',
 1),

(17, 66, 2, 'Upright',
 'Ability to balance competing responsibilities.',
 2),

(18, 65, 2, 'Upright',
 'Opportunities are abundant.',
 1),

-- ==========================================
-- Reading 7
-- ==========================================

(19, 38, 3, 'Upright',
 NULL,
 1),

(20, 11, 3, 'Upright',
 NULL,
 1),

(20, 64, 2, 'Reversed',
 NULL,
 2),

(21, 10, 3, 'Upright',
 NULL,
 1),

(21, 45, 2, 'Reversed',
 NULL,
 2),

(22, 16, 2, 'Upright',
 NULL,
 1);