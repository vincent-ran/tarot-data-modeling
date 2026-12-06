from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI"))

db = client[os.getenv("DATABASE_NAME", "tarot_project")]

collection = db[os.getenv("COLLECTION_NAME", "readings")]

collection.drop()

RAW_ROWS = [
 {
  "reading_id": 1,
  "reading_date": "2026-05-30",
  "title": "Career Reflection",
  "overall_notes": "The reading suggests correcting imbalance, approaching situations with emotional openness and intuition, and working collaboratively toward future success.",
  "spread_name": "Three Card Spread",
  "position_order": 1,
  "position_name": "Past",
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Temperance",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 14,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Reversed",
  "interpretation_notes": "Warning of imbalance; signal of concern."
 },
 {
  "reading_id": 1,
  "reading_date": "2026-05-30",
  "title": "Career Reflection",
  "overall_notes": "The reading suggests correcting imbalance, approaching situations with emotional openness and intuition, and working collaboratively toward future success.",
  "spread_name": "Three Card Spread",
  "position_order": 2,
  "position_name": "Present",
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Page of Cups",
  "arcana_type": "Minor",
  "suit": "Cups",
  "card_number": 11,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Remain open to new ideas and emotional honesty."
 },
 {
  "reading_id": 1,
  "reading_date": "2026-05-30",
  "title": "Career Reflection",
  "overall_notes": "The reading suggests correcting imbalance, approaching situations with emotional openness and intuition, and working collaboratively toward future success.",
  "spread_name": "Three Card Spread",
  "position_order": 2,
  "position_name": "Present",
  "custom_question": None,
  "draw_order": 2,
  "card_name": "King of Cups",
  "arcana_type": "Minor",
  "suit": "Cups",
  "card_number": 14,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Reversed",
  "interpretation_notes": "Trust intuition and avoid being overly influenced by others."
 },
 {
  "reading_id": 1,
  "reading_date": "2026-05-30",
  "title": "Career Reflection",
  "overall_notes": "The reading suggests correcting imbalance, approaching situations with emotional openness and intuition, and working collaboratively toward future success.",
  "spread_name": "Three Card Spread",
  "position_order": 3,
  "position_name": "Future",
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Three of Pentacles",
  "arcana_type": "Minor",
  "suit": "Pentacles",
  "card_number": 3,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Teamwork and cooperation contribute to success and shared achievement."
 },
 {
  "reading_id": 2,
  "reading_date": "2026-05-29",
  "title": "Creative Project Evaluation",
  "overall_notes": "The project appears achievable if approached with a practical mindset. Progress should focus on learning, experimentation, and iteration rather than perfection.",
  "spread_name": None,
  "position_order": 1,
  "position_name": None,
  "custom_question": "Is this creative project realistic to pursue at this time?",
  "draw_order": 1,
  "card_name": "Eight of Pentacles",
  "arcana_type": "Minor",
  "suit": "Pentacles",
  "card_number": 8,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Reversed",
  "interpretation_notes": "The goal is realistic, but perfectionism may become an obstacle."
 },
 {
  "reading_id": 2,
  "reading_date": "2026-05-29",
  "title": "Creative Project Evaluation",
  "overall_notes": "The project appears achievable if approached with a practical mindset. Progress should focus on learning, experimentation, and iteration rather than perfection.",
  "spread_name": None,
  "position_order": 2,
  "position_name": None,
  "custom_question": "What approach should be taken to move this goal forward?",
  "draw_order": 1,
  "card_name": "The Sun",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 19,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Maintain optimism and continue learning."
 },
 {
  "reading_id": 2,
  "reading_date": "2026-05-29",
  "title": "Creative Project Evaluation",
  "overall_notes": "The project appears achievable if approached with a practical mindset. Progress should focus on learning, experimentation, and iteration rather than perfection.",
  "spread_name": None,
  "position_order": 2,
  "position_name": None,
  "custom_question": "What approach should be taken to move this goal forward?",
  "draw_order": 2,
  "card_name": "Two of Wands",
  "arcana_type": "Minor",
  "suit": "Wands",
  "card_number": 2,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Explore possibilities and plan ahead."
 },
 {
  "reading_id": 2,
  "reading_date": "2026-05-29",
  "title": "Creative Project Evaluation",
  "overall_notes": "The project appears achievable if approached with a practical mindset. Progress should focus on learning, experimentation, and iteration rather than perfection.",
  "spread_name": None,
  "position_order": 2,
  "position_name": None,
  "custom_question": "What approach should be taken to move this goal forward?",
  "draw_order": 3,
  "card_name": "Three of Wands",
  "arcana_type": "Minor",
  "suit": "Wands",
  "card_number": 3,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Pursue creativity and future growth."
 },
 {
  "reading_id": 3,
  "reading_date": "2024-07-29",
  "title": "Personal Wellness Reflection",
  "overall_notes": "The reading reflects optimism, fluctuating motivation, and a period of personal transition. Growth depends on intentional action and adapting to change.",
  "spread_name": None,
  "position_order": 1,
  "position_name": None,
  "custom_question": "How am I approaching new opportunities?",
  "draw_order": 1,
  "card_name": "The Fool",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 0,
  "deck_name": "Fantasy Tarot A",
  "orientation": "Upright",
  "interpretation_notes": None
 },
 {
  "reading_id": 3,
  "reading_date": "2024-07-29",
  "title": "Personal Wellness Reflection",
  "overall_notes": "The reading reflects optimism, fluctuating motivation, and a period of personal transition. Growth depends on intentional action and adapting to change.",
  "spread_name": None,
  "position_order": 2,
  "position_name": None,
  "custom_question": "How is my current level of personal motivation?",
  "draw_order": 1,
  "card_name": "Two of Wands",
  "arcana_type": "Minor",
  "suit": "Wands",
  "card_number": 2,
  "deck_name": "Fantasy Tarot A",
  "orientation": "Reversed",
  "interpretation_notes": None
 },
 {
  "reading_id": 3,
  "reading_date": "2024-07-29",
  "title": "Personal Wellness Reflection",
  "overall_notes": "The reading reflects optimism, fluctuating motivation, and a period of personal transition. Growth depends on intentional action and adapting to change.",
  "spread_name": None,
  "position_order": 3,
  "position_name": None,
  "custom_question": "How am I adapting to change?",
  "draw_order": 1,
  "card_name": "Six of Swords",
  "arcana_type": "Minor",
  "suit": "Swords",
  "card_number": 6,
  "deck_name": "Fantasy Tarot A",
  "orientation": "Upright",
  "interpretation_notes": None
 },
 {
  "reading_id": 4,
  "reading_date": "2026-03-15",
  "title": "Guidance Reflection",
  "overall_notes": "The reading emphasizes gratitude, creativity, communication, stability, and intentional effort toward future growth.",
  "spread_name": None,
  "position_order": 1,
  "position_name": None,
  "custom_question": "What should I pay attention to right now?",
  "draw_order": 1,
  "card_name": "Nine of Cups",
  "arcana_type": "Minor",
  "suit": "Cups",
  "card_number": 9,
  "deck_name": "Fantasy Tarot B",
  "orientation": None,
  "interpretation_notes": None
 },
 {
  "reading_id": 4,
  "reading_date": "2026-03-15",
  "title": "Guidance Reflection",
  "overall_notes": "The reading emphasizes gratitude, creativity, communication, stability, and intentional effort toward future growth.",
  "spread_name": None,
  "position_order": 2,
  "position_name": None,
  "custom_question": "Why is this important?",
  "draw_order": 1,
  "card_name": "Queen of Swords",
  "arcana_type": "Minor",
  "suit": "Swords",
  "card_number": 13,
  "deck_name": "Fantasy Tarot B",
  "orientation": None,
  "interpretation_notes": None
 },
 {
  "reading_id": 4,
  "reading_date": "2026-03-15",
  "title": "Guidance Reflection",
  "overall_notes": "The reading emphasizes gratitude, creativity, communication, stability, and intentional effort toward future growth.",
  "spread_name": None,
  "position_order": 3,
  "position_name": None,
  "custom_question": "How should I act on this information?",
  "draw_order": 1,
  "card_name": "Four of Wands",
  "arcana_type": "Minor",
  "suit": "Wands",
  "card_number": 4,
  "deck_name": "Fantasy Tarot B",
  "orientation": None,
  "interpretation_notes": None
 },
 {
  "reading_id": 5,
  "reading_date": "2024-02-22",
  "title": None,
  "overall_notes": "Balance exists between highs and lows. Current conflict serves a purpose, and perseverance through steady work supports future progress.",
  "spread_name": None,
  "position_order": 1,
  "position_name": None,
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Wheel of Fortune",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 10,
  "deck_name": "Fantasy Tarot A",
  "orientation": None,
  "interpretation_notes": None
 },
 {
  "reading_id": 5,
  "reading_date": "2024-02-22",
  "title": None,
  "overall_notes": "Balance exists between highs and lows. Current conflict serves a purpose, and perseverance through steady work supports future progress.",
  "spread_name": None,
  "position_order": 2,
  "position_name": None,
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Five of Swords",
  "arcana_type": "Minor",
  "suit": "Swords",
  "card_number": 5,
  "deck_name": "Fantasy Tarot A",
  "orientation": None,
  "interpretation_notes": None
 },
 {
  "reading_id": 5,
  "reading_date": "2024-02-22",
  "title": None,
  "overall_notes": "Balance exists between highs and lows. Current conflict serves a purpose, and perseverance through steady work supports future progress.",
  "spread_name": None,
  "position_order": 3,
  "position_name": None,
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Knight of Pentacles",
  "arcana_type": "Minor",
  "suit": "Pentacles",
  "card_number": 12,
  "deck_name": "Fantasy Tarot A",
  "orientation": None,
  "interpretation_notes": None
 },
 {
  "reading_id": 6,
  "reading_date": "2026-05-29",
  "title": "Positive Qualities Reflection",
  "overall_notes": "The reading emphasizes responsibility, commitment, adaptability, opportunity, and recognizing personal strengths. Growth is supported through balance, discipline, and continued development.",
  "spread_name": None,
  "position_order": 1,
  "position_name": None,
  "custom_question": "What strengths stand out?",
  "draw_order": 1,
  "card_name": "Ten of Wands",
  "arcana_type": "Minor",
  "suit": "Wands",
  "card_number": 10,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Takes responsibility seriously and follows through on commitments."
 },
 {
  "reading_id": 6,
  "reading_date": "2026-05-29",
  "title": "Positive Qualities Reflection",
  "overall_notes": "The reading emphasizes responsibility, commitment, adaptability, opportunity, and recognizing personal strengths. Growth is supported through balance, discipline, and continued development.",
  "spread_name": None,
  "position_order": 2,
  "position_name": None,
  "custom_question": "What abilities should I trust?",
  "draw_order": 1,
  "card_name": "The Lovers",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 6,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Reversed",
  "interpretation_notes": "Capacity for commitment and devotion."
 },
 {
  "reading_id": 6,
  "reading_date": "2026-05-29",
  "title": "Positive Qualities Reflection",
  "overall_notes": "The reading emphasizes responsibility, commitment, adaptability, opportunity, and recognizing personal strengths. Growth is supported through balance, discipline, and continued development.",
  "spread_name": None,
  "position_order": 3,
  "position_name": None,
  "custom_question": "What qualities leave a positive impression on others?",
  "draw_order": 1,
  "card_name": "The Chariot",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 7,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Levelheadedness and responsibility."
 },
 {
  "reading_id": 6,
  "reading_date": "2026-05-29",
  "title": "Positive Qualities Reflection",
  "overall_notes": "The reading emphasizes responsibility, commitment, adaptability, opportunity, and recognizing personal strengths. Growth is supported through balance, discipline, and continued development.",
  "spread_name": None,
  "position_order": 3,
  "position_name": None,
  "custom_question": "What qualities leave a positive impression on others?",
  "draw_order": 2,
  "card_name": "Two of Pentacles",
  "arcana_type": "Minor",
  "suit": "Pentacles",
  "card_number": 2,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Ability to balance competing responsibilities."
 },
 {
  "reading_id": 6,
  "reading_date": "2026-05-29",
  "title": "Positive Qualities Reflection",
  "overall_notes": "The reading emphasizes responsibility, commitment, adaptability, opportunity, and recognizing personal strengths. Growth is supported through balance, discipline, and continued development.",
  "spread_name": None,
  "position_order": 4,
  "position_name": None,
  "custom_question": "What area of growth should I focus on?",
  "draw_order": 1,
  "card_name": "Ace of Pentacles",
  "arcana_type": "Minor",
  "suit": "Pentacles",
  "card_number": 1,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": "Opportunities are abundant."
 },
 {
  "reading_id": 7,
  "reading_date": "2026-11-22",
  "title": "Life Transition Reflection",
  "overall_notes": "One set of cards reflects a major life transition and movement into a new phase. The second set reflects uncertainty surrounding an important interpersonal situation and future direction. The Devil as a clarifier highlights attachment to the outcome and the importance of maintaining perspective.",
  "spread_name": "Three Card Spread",
  "position_order": 1,
  "position_name": "Past",
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Two of Wands",
  "arcana_type": "Minor",
  "suit": "Wands",
  "card_number": 2,
  "deck_name": "Fantasy Tarot C",
  "orientation": "Upright",
  "interpretation_notes": None
 },
 {
  "reading_id": 7,
  "reading_date": "2026-11-22",
  "title": "Life Transition Reflection",
  "overall_notes": "One set of cards reflects a major life transition and movement into a new phase. The second set reflects uncertainty surrounding an important interpersonal situation and future direction. The Devil as a clarifier highlights attachment to the outcome and the importance of maintaining perspective.",
  "spread_name": "Three Card Spread",
  "position_order": 2,
  "position_name": "Present",
  "custom_question": None,
  "draw_order": 1,
  "card_name": "Wheel of Fortune",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 10,
  "deck_name": "Fantasy Tarot C",
  "orientation": "Upright",
  "interpretation_notes": None
 },
 {
  "reading_id": 7,
  "reading_date": "2026-11-22",
  "title": "Life Transition Reflection",
  "overall_notes": "One set of cards reflects a major life transition and movement into a new phase. The second set reflects uncertainty surrounding an important interpersonal situation and future direction. The Devil as a clarifier highlights attachment to the outcome and the importance of maintaining perspective.",
  "spread_name": "Three Card Spread",
  "position_order": 2,
  "position_name": "Present",
  "custom_question": None,
  "draw_order": 2,
  "card_name": "King of Swords",
  "arcana_type": "Minor",
  "suit": "Swords",
  "card_number": 14,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Reversed",
  "interpretation_notes": None
 },
 {
  "reading_id": 7,
  "reading_date": "2026-11-22",
  "title": "Life Transition Reflection",
  "overall_notes": "One set of cards reflects a major life transition and movement into a new phase. The second set reflects uncertainty surrounding an important interpersonal situation and future direction. The Devil as a clarifier highlights attachment to the outcome and the importance of maintaining perspective.",
  "spread_name": "Three Card Spread",
  "position_order": 3,
  "position_name": "Future",
  "custom_question": None,
  "draw_order": 1,
  "card_name": "The Hermit",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 9,
  "deck_name": "Fantasy Tarot C",
  "orientation": "Upright",
  "interpretation_notes": None
 },
 {
  "reading_id": 7,
  "reading_date": "2026-11-22",
  "title": "Life Transition Reflection",
  "overall_notes": "One set of cards reflects a major life transition and movement into a new phase. The second set reflects uncertainty surrounding an important interpersonal situation and future direction. The Devil as a clarifier highlights attachment to the outcome and the importance of maintaining perspective.",
  "spread_name": "Three Card Spread",
  "position_order": 3,
  "position_name": "Future",
  "custom_question": None,
  "draw_order": 2,
  "card_name": "Nine of Wands",
  "arcana_type": "Minor",
  "suit": "Wands",
  "card_number": 9,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Reversed",
  "interpretation_notes": None
 },
 {
  "reading_id": 7,
  "reading_date": "2026-11-22",
  "title": "Life Transition Reflection",
  "overall_notes": "One set of cards reflects a major life transition and movement into a new phase. The second set reflects uncertainty surrounding an important interpersonal situation and future direction. The Devil as a clarifier highlights attachment to the outcome and the importance of maintaining perspective.",
  "spread_name": "Three Card Spread",
  "position_order": 4,
  "position_name": None,
  "custom_question": "Clarifier",
  "draw_order": 1,
  "card_name": "The Devil",
  "arcana_type": "Major",
  "suit": None,
  "card_number": 15,
  "deck_name": "Fantasy Tarot B",
  "orientation": "Upright",
  "interpretation_notes": None
 }

]

readings = {}

for row in RAW_ROWS:

    reading_id = row["reading_id"]

    if reading_id not in readings:

        readings[reading_id] = {
            "readingId": reading_id,
            "readingDate": row["reading_date"],
            "title": row["title"],
            "spreadName": row["spread_name"],
            "overallNotes": row["overall_notes"],
            "decksUsed": set(),
            "positions": {}
        }

    readings[reading_id]["decksUsed"].add(row["deck_name"])

    pos_key = row["position_order"]

    if pos_key not in readings[reading_id]["positions"]:

        readings[reading_id]["positions"][pos_key] = {
            "positionOrder": row["position_order"],
            "positionLabel": row["position_name"],
            "customQuestion": row["custom_question"],
            "cards": []
        }

    readings[reading_id]["positions"][pos_key]["cards"].append(
        {
            "drawOrder": row["draw_order"],
            "cardName": row["card_name"],
            "arcanaType": row["arcana_type"],
            "suit": row["suit"],
            "cardNumber": row["card_number"],
            "orientation": row["orientation"],
            "deckName": row["deck_name"],
            "interpretationNotes": row["interpretation_notes"]
        }
    )

documents = []

for reading in readings.values():

    reading["decksUsed"] = sorted(
        list(reading["decksUsed"])
    )

    reading["positions"] = sorted(
        reading["positions"].values(),
        key=lambda p: p["positionOrder"]
    )

    for position in reading["positions"]:

        position["cards"] = sorted(
            position["cards"],
            key=lambda c: c["drawOrder"]
        )

    documents.append(reading)

print(f"Built {len(documents)} documents.")

collection.insert_many(documents)

print(f"Inserted {len(documents)} readings.")

client.close()