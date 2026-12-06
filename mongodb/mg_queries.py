# Query 1: Retrieve a complete reading record

def get_complete_reading(collection, reading_id):

    return collection.find_one(
        {"readingId": reading_id},
        {"_id": 0}
    )


# Query 2: Retrieve readings containing non-standard structures (e.g., custom questions or multiple cards in a position)

def get_non_standard_readings(collection):

    return list(
        collection.find(
            {
                "$or": [
                    {"spreadName": None},
                    {"positions.customQuestion": {"$ne": None}},
                    {"positions.cards.1": {"$exists": True}}
                ]
            },
            {"_id": 0}
        )
    )


# Query 3: Count all occurrences of a specified card

def count_card_occurrences(collection, card_name):

    pipeline = [

        {"$unwind": "$positions"},
        {"$unwind": "$positions.cards"},

        {
            "$match": {
                "positions.cards.cardName": card_name
            }
        },

        {
            "$count": "drawCount"
        }
    ]

    result = list(collection.aggregate(pipeline))

    return result[0]["drawCount"] if result else 0


# Query 4: Count all reversed occurrences of a specified card

def count_reversed_card_occurrences(
    collection,
    card_name
):

    pipeline = [

        {"$unwind": "$positions"},
        {"$unwind": "$positions.cards"},

        {
            "$match": {
                "positions.cards.cardName": card_name,
                "positions.cards.orientation": "Reversed"
            }
        },

        {
            "$count": "drawCount"
        }
    ]

    result = list(collection.aggregate(pipeline))

    return result[0]["drawCount"] if result else 0


# Query 5: Identify the most frequently drawn card within a specified date range

def most_frequent_card(
    collection,
    start_date,
    end_date
):

    pipeline = [

        {
            "$match": {
                "readingDate": {
                    "$gte": start_date,
                    "$lte": end_date
                }
            }
        },

        {"$unwind": "$positions"},
        {"$unwind": "$positions.cards"},

        {
            "$group": {
                "_id": "$positions.cards.cardName",
                "drawCount": {"$sum": 1}
            }
        },

        {
            "$sort": {
                "drawCount": -1,
                "_id": 1
            }
        },

        {"$limit": 1}
    ]

    result = list(collection.aggregate(pipeline))

    return result[0] if result else None