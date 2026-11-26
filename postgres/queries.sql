-- Query 1: Retrieve a complete reading

SELECT
    r.reading_id,
    r.reading_date,
    r.title,
    rp.reading_position_id,
    COALESCE(sp.position_name, rp.custom_question) AS position_label,
    cd.draw_order,
    c.card_name,
    cd.orientation,
    d.deck_name,
    cd.interpretation_notes AS card_interpretation_notes,
    r.overall_notes
FROM reading r
JOIN reading_position rp
    ON r.reading_id = rp.reading_id
LEFT JOIN spread_position sp
    ON rp.spread_position_id = sp.spread_position_id
JOIN card_draw cd
    ON rp.reading_position_id = cd.reading_position_id
JOIN card c
    ON cd.card_id = c.card_id
JOIN deck d
    ON cd.deck_id = d.deck_id
WHERE r.reading_id = 7
ORDER BY rp.position_order, cd.draw_order;


-- Query 2: Retrieve a reading containing custom questions or multiple cards in a position.
-- FIX BASED ON HOW QUERY 1 IS CONSTRUCTED: QUERY 2 SHOULD RETURN 1 READING.

SELECT DISTINCT
    r.reading_id,
    r.reading_date,
    r.title
FROM reading r
JOIN reading_position rp
    ON r.reading_id = rp.reading_id
WHERE r.spread_id IS NULL
   OR rp.custom_question IS NOT NULL
   OR rp.reading_position_id IN (
        SELECT reading_position_id
        FROM card_draw
        GROUP BY reading_position_id
        HAVING COUNT(*) > 1
      )
ORDER BY r.reading_date;

-- Query 3: Find count of all occurrences of a specified card

SELECT
    c.card_name,
    COUNT(*) AS draw_count
FROM card_draw cd
JOIN card c
    ON cd.card_id = c.card_id
JOIN reading_position rp
    ON cd.reading_position_id = rp.reading_position_id
JOIN reading r
    ON rp.reading_id = r.reading_id
WHERE c.card_name = 'Wheel of Fortune'
GROUP BY c.card_name
ORDER BY draw_count DESC, c.card_name;

-- Query 4: Find count of all reversed occurrences of a specified card

SELECT
    c.card_name,
    cd.orientation,
    COUNT(*) AS draw_count
FROM card_draw cd
JOIN card c
    ON cd.card_id = c.card_id
JOIN reading_position rp
    ON cd.reading_position_id = rp.reading_position_id
JOIN reading r
    ON rp.reading_id = r.reading_id
WHERE c.card_name = 'Two of Wands'
  AND cd.orientation = 'Reversed'
GROUP BY c.card_name, cd.orientation
ORDER BY draw_count DESC, c.card_name;

-- Query 5: Find the most frequently drawn cards within a date range

SELECT
    c.card_name,
    COUNT(*) AS draw_count
FROM card_draw cd
JOIN card c
    ON cd.card_id = c.card_id
JOIN reading_position rp
    ON cd.reading_position_id = rp.reading_position_id
JOIN reading r
    ON rp.reading_id = r.reading_id
WHERE r.reading_date BETWEEN '2024-01-01' AND '2026-12-31'
GROUP BY c.card_name
ORDER BY draw_count DESC, c.card_name
LIMIT 1;