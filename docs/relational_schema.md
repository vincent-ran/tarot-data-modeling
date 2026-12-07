# tarot-data-modeling - Relational Schema

## Reading

Represents an individual tarot reading event.

```sql
Reading(
    reading_id PK,
    reading_date,
    title NULL,
    overall_notes NULL,
    spread_id FK NULL
)
```
### Notes

- `title` is optional because some readings may be untitled.
- `overall_notes` stores the overall interpretation or synthesis of the reading.
- `spread_id` is nullable because a reading may either follow a predefined spread or consist of one or more custom questions.

### Examples

Formal reading:

```text
Title: Career Reading
Spread: Three Card Spread
```

Custom reading:

```text
Title: Should I pursue this opportunity?
Spread: NULL
```

This design allows both structured and ad-hoc readings to be represented without requiring a predefined spread.

---

## Spread

Spread represents a reusable reading structure or template.

```sql
Spread(
    spread_id PK,
    spread_name,
    spread_description NULL
)
```

### Notes

- Spread definitions are stored separately from reading history.
- A spread may be reused across many readings.

### Examples

```text
Three Card Spread

Celtic Cross

Seven-Card Horseshoe
```

---

## SpreadPosition

Represents a position defined by a spread template.

```sql
SpreadPosition(
    spread_position_id PK,
    spread_id FK,
    position_name,
    position_order,
    default_question NULL
)
```

### Notes

- Represents a blueprint/template position.
- Positions are defined once and can be reused across many readings.
- Position-specific questions may be stored as defaults.

### Examples

```text
Past
Present
Future
```

or

```text
Challenge
Advice
Outcome
```

These positions belong to the template rather than to a specific reading.

---

## ReadingPosition

Represents an actual position instance within a specific reading.

```sql
ReadingPosition(
    reading_position_id PK,
    reading_id FK,
    spread_position_id FK NULL,
    custom_question NULL,
    position_order
)
```

### Notes

- Stores positions used during a specific reading instance.
- Separates historical reading data from reusable spread structure.
- Supports both spread-based positions and ad-hoc/custom positions.
    - `spread_position_id` is nullable to support custom positions that are not derived from a predefined spread.
    - `custom_question` supports ad-hoc readings and personalized questions.
    - `position_order` determines the sequence of positions within an individual reading.
- Historical position labels are obtained through the referenced SpreadPosition rather than stored independently within ReadingPosition. As a result, changes to a reusable spread template may affect how historical position names are displayed.

### Example: Template-Based Position

```sql
spread_position_id = 1
custom_question = NULL
```

Meaning:

```text
Past
```

obtained through the referenced SpreadPosition.

### Example: Custom Position

```sql
spread_position_id = NULL

custom_question =
"What should I know?"
```

Meaning:

```text
Position 1:
What should I know?
```

No predefined spread position is required.

### Example: Mixed Reading

```text
Position 1:
Past

Position 2:
"What lesson am I revisiting?"
```

The model supports both predefined and custom positions within the same reading.

---

## Card

Card represents a tarot card that may appear in one or more readings.

```sql
Card(
    card_id PK,
    card_name,
    arcana_type,
    suit NULL,
    card_number
)
```

### Notes

- `card_name` and `arcana_type` are required.
- `suit` is nullable because Major Arcana cards do not belong to a suit.
- Card meanings are intentionally not stored because the project focuses on recording reading history rather than maintaining a tarot knowledge base.

### Example

```sql
The Fool

arcana_type = Major
suit = NULL
```

---

## CardDraw

Represents an individual card-draw event.

```sql
CardDraw(
    draw_id PK,
    reading_position_id FK,
    card_id FK,
    deck_id FK,
    orientation NULL,
    interpretation_notes NULL,
    draw_order
)
```

### Notes

- Represents the lowest-level event in the model.
- Stores actual card occurrences.
- Every CardDraw is associated with exactly one Deck.
- A ReadingPosition may contain multiple CardDraw records.
- `orientation` belongs to CardDraw because upright and reversed cards represent different draw events when orientation is recorded.
- `draw_order` supports multiple cards within the same position.
- `draw_order` determines the sequence of cards within an individual ReadingPosition. This is separate from `position_order`, which determines the sequence of positions within a reading.
- `deck_id` supports multi-deck readings by associating each card occurrence with a deck source.
- Each card draw references a centralized Card record and Deck record rather than duplicating their metadata.

### Example

These are two distinct CardDraw events:

```text
Death (Upright)

Death (Reversed)
```

Even though the underlying card is the same.

### Multiple Cards Per Position

The model supports positions containing multiple cards.

Example:

```text
Question:
What should I focus on?

Cards:

1. Hermit
2. Moon
3. Fool
```

This design justifies:

```text
ReadingPosition 1 ---- N CardDraw
```

and the inclusion of:

```sql
draw_order
```

within CardDraw.

### Context Retrieval

CardDraw intentionally stores only the information necessary for the draw event itself.

Reading context is obtained through foreign-key relationships:

```text
CardDraw
    ↓
ReadingPosition
    ↓
Reading
```

Spread context may be obtained through:

```text
CardDraw
    ↓
ReadingPosition
    ↓
SpreadPosition
    ↓
Spread
```

As a result, CardDraw intentionally does not store:

```sql
reading_title

spread_name

position_name

default_question

custom_question
```

This avoids redundancy and keeps contextual information in the entities where it logically belongs.

---

## Deck

Deck represents a tarot deck that may be used during a reading.

```sql
Deck(
    deck_id PK,
    deck_name
)
```

### Notes

- Deck information is separated from Reading to support readings that use multiple decks.
- A deck may be reused across many readings.

---

## ReadingDeck

Associative relation resolving the many-to-many relationship between Reading and Deck.

```sql
ReadingDeck(
    reading_id PK/FK,
    deck_id PK/FK
)
```

### Business Rule

- A reading may use one or more decks.
- A deck may appear in zero or many readings.

### Notes

- ReadingDeck records which decks are associated with an entire reading.
- CardDraw independently records the specific deck used for each individual card draw.
- This distinction allows a reading to use multiple decks while preserving the source of each individual card occurrence.

### Example

```text
Reading #15

Decks Used:
- Rider-Waite-Smith
- Wild Unknown
```

---

# Foreign Key References

```sql
Reading.spread_id
    → Spread.spread_id

SpreadPosition.spread_id
    → Spread.spread_id

ReadingPosition.reading_id
    → Reading.reading_id

ReadingPosition.spread_position_id
    → SpreadPosition.spread_position_id

CardDraw.reading_position_id
    → ReadingPosition.reading_position_id

CardDraw.card_id
    → Card.card_id

CardDraw.deck_id
    → Deck.deck_id

ReadingDeck.reading_id
    → Reading.reading_id

ReadingDeck.deck_id
    → Deck.deck_id
```

---

# Data Integrity Constraints

The PostgreSQL implementation uses primary keys, foreign keys, unique constraints, and check constraints to enforce data integrity at the database level.

## Primary and Foreign Keys

  - Every entity has a primary key, with the exception of ReadingDeck, which uses a composite primary key consisting of `reading_id` and `deck_id`.
- Foreign keys enforce valid relationships between readings, spreads, positions, cards, and decks.
- Deleting a reading cascades to its associated reading positions and reading-deck associations.
- Deleting a spread cascades to its associated spread positions.
- Deleting a referenced card or deck is restricted to prevent invalidating existing card-draw records.

## Check Constraints

The following restrictions are enforced:

- Spread position order must be greater than zero.
- Reading position order must be greater than zero.
- Card draw order must be greater than zero.
- Card numbers cannot be negative.
- Arcana types are restricted to Major and Minor.
- Suits are restricted to Wands, Cups, Swords, and Pentacles, or `NULL`.
- Major Arcana cards must have a `NULL` suit.
- Minor Arcana cards must have a non-`NULL` suit.
- Card orientations are restricted to Upright and Reversed, or `NULL`.

## Unique Constraints

- Spread position ordering must be unique within each spread.
- Reading position ordering must be unique within each reading.
- Card draw ordering must be unique within each reading position.
- Deck names must be unique.

These constraints help prevent invalid or inconsistent records from being inserted into the relational database.

---

# Overall Modeling Approach

The model was refined through domain validation and supports multi-deck readings, custom readings, and multiple-card positions identified during requirements analysis and validation.

Template Structure:

```text
Spread
    ↓
SpreadPosition
```

Template entities define reusable reading structures that may be applied across many readings.

Historical Reading Data:

```text
Reading
    ↓
ReadingPosition
    ↓
CardDraw
```

This separation allows the system to support:

- Traditional spread-based readings
- Fully custom readings
- Multiple cards per position
- Multi-deck readings
- Historical card occurrence tracking
- Reversed card occurrence tracking
- Frequency analysis across readings

while avoiding unnecessary duplication of contextual information.

By separating reusable templates from historical reading events, the model preserves their independence while allowing complete readings to be reconstructed through relational queries.

## Additional Analytical Support and Future Enhancements

### Derived Card Categories

The current model stores:

```sql
arcana_type
suit
card_number
```

These attributes are sufficient for the project's required operations while avoiding unnecessary duplication of derived information.

To support additional analytical reporting, a derived card category view is implemented in PostgreSQL.

Example derived categories:

```sql
Major
Minor Numbered
Court
```

Classification logic:

```sql
IF arcana_type = 'Major'
    THEN Major

ELSE IF card_number BETWEEN 1 AND 10
    THEN Minor Numbered

ELSE
    Court
```

The view allows card categories to be derived when queried rather than stored redundantly within the Card table.

Potential analytical extensions include:

- How frequently do Major Arcana cards appear?
- How frequently do Court Cards appear?
- How frequently do Numbered Minor Arcana cards appear?

Future versions may expand the classification system to support additional deck types, such as Oracle decks.

### Multi-Deck Validation
The current schema records deck usage at two levels:

- ReadingDeck identifies all decks associated with a reading.
- CardDraw identifies the specific deck used for each individual card draw.

However, the current implementation does not enforce that every `CardDraw.deck_id` must also appear in the corresponding reading's ReadingDeck associations.

A future enhancement could introduce additional database-level validation to enforce this relationship. This was left outside the scope of the current project.