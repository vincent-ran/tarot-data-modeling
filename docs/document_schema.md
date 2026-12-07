# tarot-data-modeling - Document Schema

## Reading Document

Each document in the `readings` collection represents an individual tarot reading event.

Rather than distributing reading information across multiple collections, the document embeds positions, card draws, deck information, and interpretation notes within a single document.

```javascript
{
    _id: ObjectId,
    readingId,
    readingDate,
    title,
    spreadName,
    overallNotes,
    decksUsed: [],
    positions: [
        {
            positionOrder,
            positionLabel,
            customQuestion,
            cards: [
                {
                    drawOrder,
                    cardName,
                    arcanaType,
                    suit,
                    cardNumber,
                    orientation,
                    deckName,
                    interpretationNotes
                }
            ]
        }
    ]
}
```

### Notes
- Each document represents one complete reading.
- MongoDB automatically generates `_id` as the document's unique identifier.
- `readingId` is retained as an application-level identifier for referencing individual readings.
- `readingDate` stores the date associated with the reading.
- `title` is optional because some readings may be untitled.
- `spreadName` stores the name of the spread used during the reading. It is nullable for custom readings.
- `overallNotes` stores the overall interpretation or synthesis of the reading.
- `decksUsed` contains the names of all decks used during the reading.
- `positions` contains an array of position documents associated with the reading.

Unlike the relational implementation, the MongoDB design does not maintain separate collections for spreads, spread positions, reading positions, cards, or decks.

Information that would otherwise require foreign-key relationships is embedded directly within the reading document.

---

## Position

Each position is embedded within the `positions` array of a reading document.

```javascript
{
    positionOrder,
    positionLabel,
    customQuestion,
    cards: []
}
```

### Notes
- `positionOrder` determines the position's order within the reading.
- `positionLabel` stores the position name, such as Past, Present, or Future.
- `customQuestion` stores an optional personalized question associated with the position.
- `cards` contains an array of card draws associated with that position.

Position information is stored directly within the reading rather than referencing a reusable SpreadPosition document.

This allows predefined and custom positions to coexist within the same reading.

### Example: Template-Based Position

```javascript
{
    positionOrder: 1,
    positionLabel: "Past",
    customQuestion: null
}
```

### Example: Custom Position

```javascript
{
    positionOrder: 1,
    positionLabel: "Position 1",
    customQuestion: "What should I know?"
}
```

This structure allows readings to contain variable numbers of positions without requiring additional collections or changes to the document structure.

---

## Card Draw

Each card draw is embedded within the `cards` array of a position.

```javascript
{
    drawOrder,
    cardName,
    arcanaType,
    suit,
    cardNumber,
    orientation,
    deckName,
    interpretationNotes
}
```

### Notes

- Represents an individual card-draw event.
- `drawOrder` determines the order of cards within a position.
- `cardName` identifies the drawn card.
- `arcanaType` identifies whether the card belongs to the Major or Minor Arcana.
- `suit` stores the card's suit when applicable.
- `cardNumber` stores the card's associated number.
- `orientation` records whether the card was upright, reversed, or unspecified.
- `deckName` identifies the deck used for the individual draw.
- `interpretationNotes` stores notes specific to that card occurrence.

Card metadata is intentionally embedded within each card draw rather than maintained in a separate collection.

This allows card occurrences to be analyzed using their associated metadata without requiring additional lookups or joins.

### Multiple Cards Per Position

The model supports multiple card draws within a single position through the embedded `cards` array.

Example:

```javascript
{
    positionOrder: 1,
    positionLabel: "Advice",
    customQuestion: null,
    cards: [
        {
            drawOrder: 1,
            cardName: "Hermit"
        },
        {
            drawOrder: 2,
            cardName: "Moon"
        },
        {
            drawOrder: 3,
            cardName: "Fool"
        }
    ]
}
```

Each card draw retains its own orientation, deck information, and interpretation notes.

This allows multiple cards and clarifier draws to be represented without introducing additional document relationships.

---

## Deck Information

Deck information is represented in two locations within the reading document.

The `decksUsed` array maintains a list of decks associated with the reading.

```javascript
decksUsed: [
    "Rider-Waite-Smith",
    "Wild Unknown"
]
```

Individual card draws also contain a `deckName` field identifying the specific deck used for that occurrence.

## Notes

- A reading may contain multiple decks.
- Each card draw is associated with its respective deck through `deckName`.
- Deck names are embedded directly rather than referencing a separate Deck collection.

Maintaining both the reading-level deck list and individual draw-level deck references allows the document to describe which decks were used while preserving the source of each card occurrence.

---

## Document Modeling Approach

The MongoDB implementation was derived from the relational model by reconstructing each reading as a self-contained document.

Rather than recreating the relational tables and foreign-key relationships within MongoDB, related information was embedded directly within reading documents.

The resulting structure follows this hierarchy:

```text
Reading
    |
    |-- Decks Used
    |
    |-- Position 1
    |       |
    |       |-- Card Draw 1
    |       |-- Card Draw 2
    |
    |-- Position 2
    |       |
    |       |-- Card Draw 1
    |
    |-- Position 3
            |
            |-- Card Draw 1
```

This approach eliminates the need to reconstruct individual readings through multiple relationships.

### Embedding Versus Normalization

The MongoDB implementation intentionally duplicates certain information that PostgreSQL maintains in separate normalized tables.

For example:

- Card metadata is repeated within individual card draws.
- Spread names are stored directly within reading documents.
- Position labels are stored directly within their respective reading documents.
- Deck names are stored within the reading and individual card draws.

This introduces redundancy but allows each reading to remain independent of external document references.

An additional consequence of this design is that spread names and position labels are preserved as they existed when the reading was recorded. Because the reading stores these values directly rather than referencing reusable spread templates, later changes to a template do not automatically alter previously recorded readings.

This was a natural consequence of choosing a self-contained document model rather than recreating the relational structure.

### Historical Analysis

Although the document model simplifies retrieval of individual readings, analytical operations across multiple readings require traversing embedded arrays.

Card occurrence and frequency queries use MongoDB aggregation pipelines to process the `positions` and `cards` arrays.

The `$unwind` stage separates embedded array elements for subsequent filtering and grouping operations.

This allows MongoDB to support the same historical analysis operations implemented in PostgreSQL, although the queries require additional aggregation stages.

### Design Trade-Offs

The document model prioritizes:

- Retrieval of complete readings
- Flexible reading structures
- Multiple cards per position
- Custom questions and positions
- Multiple decks within a reading
- Self-contained historical records

The primary trade-off is increased data redundancy and greater responsibility for maintaining consistency.

For example, correcting card metadata would require updating the affected reading documents rather than updating a single centralized card record.

Similarly, because the document structure does not use the relational implementation's foreign-key constraints, consistency between embedded values must be maintained through the application or additional database validation.

The resulting design favors document independence and retrieval simplicity over normalization and centralized data management.

---

## Future Enhancement Ideas

### Schema Validation

The current implementation relies primarily on the application and document structure to maintain consistency.

MongoDB supports JSON Schema validation, which could be introduced to enforce requirements such as:

- Required reading fields
- Valid card orientations
- Valid arcana types
- Expected data types
- Required position and card draw fields

This would provide additional structural enforcement without requiring the relational model's table-based design.

### Card Metadata Management

Because card metadata is embedded within individual reading documents, correcting an existing card's metadata would require updating multiple documents.

A future implementation could introduce a separate card collection and reference card records from individual draws.

However, this would introduce additional lookups and reduce the self-contained nature of the current design.

The current implementation intentionally retains embedded metadata to support complete reading retrieval and historical analysis without external card references.

### Analytical Extensions

The existing document structure could also support additional aggregation operations, including:

- Major versus Minor Arcana frequency
- Suit frequency analysis
- Court card frequency
- Deck usage comparisons
- Historical orientation trends

These operations could be implemented using additional aggregation pipelines without fundamentally changing the document structure.