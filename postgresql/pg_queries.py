import psycopg

def get_complete_reading(conn, reading_id):

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            r.reading_id,
            r.reading_date,
            r.title,
            rp.reading_position_id,
            COALESCE(
                sp.position_name,
                rp.custom_question
            ) AS position_label,
            cd.draw_order,
            c.card_name,
            cd.orientation,
            d.deck_name,
            cd.interpretation_notes
                AS card_interpretation_notes,
            r.overall_notes
        FROM reading r
        JOIN reading_position rp
            ON r.reading_id = rp.reading_id
        LEFT JOIN spread_position sp
            ON rp.spread_position_id =
               sp.spread_position_id
        JOIN card_draw cd
            ON rp.reading_position_id =
               cd.reading_position_id
        JOIN card c
            ON cd.card_id = c.card_id
        JOIN deck d
            ON cd.deck_id = d.deck_id
        WHERE r.reading_id = %s
        ORDER BY
            rp.position_order,
            cd.draw_order;
        """,
        (reading_id,)
    )

    return cursor.fetchall()


def get_non_standard_readings(conn):

    cursor = conn.cursor()

    cursor.execute(
        """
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
        """
    )

    return cursor.fetchall()


def count_card_occurrences(
    conn,
    card_name
):

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            c.card_name,
            COUNT(*) AS draw_count
        FROM card_draw cd
        JOIN card c
            ON cd.card_id = c.card_id
        JOIN reading_position rp
            ON cd.reading_position_id =
               rp.reading_position_id
        JOIN reading r
            ON rp.reading_id = r.reading_id
        WHERE c.card_name = %s
        GROUP BY c.card_name
        ORDER BY draw_count DESC,
                 c.card_name;
        """,
        (card_name,)
    )

    return cursor.fetchone()


def count_reversed_card_occurrences(
    conn,
    card_name
):

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            c.card_name,
            cd.orientation,
            COUNT(*) AS draw_count
        FROM card_draw cd
        JOIN card c
            ON cd.card_id = c.card_id
        JOIN reading_position rp
            ON cd.reading_position_id =
               rp.reading_position_id
        JOIN reading r
            ON rp.reading_id = r.reading_id
        WHERE c.card_name = %s
          AND cd.orientation = 'Reversed'
        GROUP BY
            c.card_name,
            cd.orientation
        ORDER BY
            draw_count DESC,
            c.card_name;
        """,
        (card_name,)
    )

    return cursor.fetchone()


def most_frequent_card(
    conn,
    start_date,
    end_date
):

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            c.card_name,
            COUNT(*) AS draw_count
        FROM card_draw cd
        JOIN card c
            ON cd.card_id = c.card_id
        JOIN reading_position rp
            ON cd.reading_position_id =
               rp.reading_position_id
        JOIN reading r
            ON rp.reading_id = r.reading_id
        WHERE r.reading_date
              BETWEEN %s AND %s
        GROUP BY c.card_name
        ORDER BY
            draw_count DESC,
            c.card_name
        LIMIT 1;
        """,
        (
            start_date,
            end_date
        )
    )

    return cursor.fetchone()