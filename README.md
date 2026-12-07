# tarot-data-modeling

A project exploring relational and document-oriented approaches to modeling tarot reading history using PostgreSQL and MongoDB.

The project implements the same application domain in both databases and compares their approaches to data modeling, querying, flexibility, and historical analysis.

## Technologies

- PostgreSQL
- MongoDB Atlas
- Python
- Psycopg
- PyMongo
- Python-dotenv

## Objectives

- Store tarot reading history.
- Support flexible reading structures.
- Track card occurrences and orientations.
- Support multiple cards per reading position.
- Support multiple decks within a reading.
- Perform historical card frequency analysis.
- Compare relational and document-oriented data models.

## Planned Operations

The following five operations are implemented in both database systems:

1. Retrieve a complete reading record.
2. Retrieve readings containing non-standard structures, such as custom questions or multiple cards in a position.
3. Count all occurrences of a specified card.
4. Count all reversed occurrences of a specified card.
5. Identify the most frequently drawn cards within a specified date range.

## Database Design

### PostgreSQL

The relational implementation uses a normalized schema consisting of eight tables:

- Reading
- Spread
- SpreadPosition
- ReadingPosition
- Card
- CardDraw
- Deck
- ReadingDeck

Primary keys, foreign keys, and check constraints maintain relationships and enforce data integrity.

### MongoDB

The document-oriented implementation stores each reading as a single document within a `readings` collection.

Positions and card draws are embedded within their corresponding reading documents. Card and spread metadata are also stored within the reading documents to support self-contained retrieval.

This approach reduces the need for relational joins but introduces deliberate data duplication.

## Repository Structure

```text
tarot-data-modeling/
│
├── postgresql/
│   ├── pg_queries.py
│   ├── queries.sql
│   ├── schema.sql
│   └── seed_data.sql
│
├── mongodb/
│   ├── mg_queries.py
│   └── mg_setup.py
│
├── docs/
│   ├── document_schema.md
│   ├── relational_schema.md
│   └── sample_reading_dataset.md
│
├── .env.example
├── .gitignore
├── LICENSE.txt
├── README.md
├── SECURITY.md
├── cli.py
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd tarot-data-modeling
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Dependencies include:

- `pymongo`
- `python-dotenv`
- `psycopg[binary]`

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

```env
MONGODB_URI=mongodb+srv://<username>:<password>@<cluster-url>/
DATABASE_NAME=tarot_project
COLLECTION_NAME=readings

PG_HOST=localhost
PG_DATABASE=tarot_project
PG_USER=postgres
PG_PASSWORD=your_password
PG_PORT=5432
```

Update the values to match your local PostgreSQL installation and MongoDB Atlas connection.

**Note:** Never commit your actual `.env` file or database credentials to GitHub.

### 5. Initialize PostgreSQL

Create the PostgreSQL database specified by `PG_DATABASE`.

Run the schema script:

```bash
psql -U postgres -d tarot_project -f postgresql/schema.sql
```

Then populate the database:

```bash
psql -U postgres -d tarot_project -f postgresql/seed_data.sql
```

Alternatively, execute both scripts through your preferred PostgreSQL client.

### 6. Initialize MongoDB

Run the MongoDB setup script:

```bash
python -m mongodb.mg_setup
```

This script:

1. Connects to MongoDB Atlas using the configured connection string.
2. Selects the specified database and collection.
3. Drops the existing collection if it exists.
4. Converts the relational sample data into nested MongoDB documents.
5. Inserts the generated documents into the collection.

**Warning:** Running this script replaces the existing contents of the configured collection.

## Running the Project

Once both databases have been initialized and the environment variables configured, launch the command-line interface:

```bash
python cli.py
```

The CLI provides access to all five operations and allows switching between PostgreSQL and MongoDB.

### CLI Operations

| Option | Operation |
|---|---|
| 1 | Retrieve Complete Reading |
| 2 | Retrieve Non-Standard Readings |
| 3 | Find Card Occurrences |
| 4 | Find Reversed Card Occurrences |
| 5 | Frequency Analysis |
| 6 | Switch Database |
| 0 | Exit |

Both implementations execute equivalent operations against their respective databases.

## Documentation

Additional project documentation is available in the `docs/` directory:

- `document_schema.md` – MongoDB document structure, embedded data, and modeling decisions.
- `relational_schema.md` – Relational schema design, relationships, constraints, and modeling decisions.
- `sample_reading_dataset.md` – Sample dataset used for the project.

## Project Scope

This project focuses on comparing the practical trade-offs between relational and document-oriented data models.

Evaluation considers:

- Schema design and normalization.
- Representation of flexible reading structures.
- Query complexity.
- Complete reading retrieval.
- Historical card occurrence tracking.
- Aggregation and frequency analysis.
- Data redundancy and consistency.

The project is intended to demonstrate how different database models can support the same application domain while introducing different design and operational trade-offs.

## Future Enhancements

Potential extensions include:

- Additional historical analysis and reporting.
- Derived card categories and analytical queries.
- Additional validation for relationships between readings and decks.
- Exploring a hybrid architecture using PostgreSQL and MongoDB together.

## License

Copyright © 2026 vincent-ran. All rights reserved.

This repository is publicly available for viewing and forking through GitHub, subject to GitHub's Terms of Service.

No permission is granted to reproduce, redistribute, modify, sublicense, or commercially exploit this project's source code or documentation without prior written permission from the copyright holder, except as granted by GitHub's Terms of Service or applicable law.

See LICENSE for the full license terms.
