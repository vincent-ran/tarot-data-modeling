# tarot-data-modeling - Relational Schema

## Reading

Represents an individual tarot reading event.

```text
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

```text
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

```text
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

```text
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

### Example: Template-Based Position

```text
spread_position_id = 1
custom_question = NULL
```

Meaning:

```text
Past
```

obtained through the referenced SpreadPosition.

### Example: Custom Position

```text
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

```text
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

```text
The Fool

arcana_type = Major
suit = NULL
```

---

## CardDraw

Represents an individual card-draw event.

```text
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
- `deck_id` supports multi-deck readings by associating each card occurrence with a deck source.
- Context is obtained through relationships rather than duplication.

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

```text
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

```text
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

```text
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

```text
ReadingDeck(
    reading_id PK/FK,
    deck_id PK/FK
)
```

### Business Rule

- A reading may use one or more decks.
- A deck may appear in zero or many readings.

### Example

```text
Reading #15

Decks Used:
- Rider-Waite-Smith
- Wild Unknown
```

The ReadingDeck entity records each deck used within a specific reading.

---

# Foreign Key References

```text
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

## Future Enhancement Ideas

### Derived Card Categories

The current model stores:

```text
arcana_type
suit
card_number
```

which are sufficient for the project's required operations.

However, to support additional analytical reporting without introducing redundant storage, a derived card category view is implemented in PostgreSQL.

Example derived categories:

```text
Major
Minor Numbered
Court
```

Classification logic:

```text
IF arcana_type = 'Major'
    THEN Major

ELSE IF card_number BETWEEN 1 AND 10
    THEN Minor Numbered

ELSE
    Court
```

The derived view supports analytical questions such as:

- How frequently do Major Arcana appear?
- How frequently do Court Cards appear?
- How frequently do Numbered Minor Arcana appear?

Future versions may expand the classification system to support additional deck types such as Oracle decks.

### Multi-Deck Validation

Future implementations may enforce that CardDraw.deck_id references a deck that is associated with the Reading through ReadingDeck.
 
This constraint is not enforced in the current model because it falls outside the scope of the project.