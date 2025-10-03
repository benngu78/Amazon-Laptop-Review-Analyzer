"""
AmazonAnalyzer.py
Phase 1 - Laptop Review Analyzer

What this script does:
- Loads reviews from reviews.txt (one review per line)
- Cleans basic punctuation and lowercases text
- Runs sentiment analysis using TextBlob
- Extracts top keywords (basic frequency after stopword removal)
- Prints summary stats (count, average sentiment, top keywords)
- Displays a word cloud to visualize frequent terms

Keep this file in the same folder as reviews.txt.
"""

# -------------------------
# Imports (libraries used)
# -------------------------
from textblob import TextBlob
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import re
import string
import csv

# -------------------------
# Configuration / constants
# -------------------------
REVIEWS_FILE = "reviews.txt"   # make sure this file exists in same folder
TOP_N_KEYWORDS = 15           # how many top words to print
WORDCLOUD_FILENAME = "wordcloud.png"  # file saved when word cloud generated

# A small stopword list to ignore common words (you can expand)
STOPWORDS = {
    "the", "and", "a", "an", "is", "it", "for", "to", "of", "this",
    "that", "in", "on", "with", "but", "was", "are", "be", "i", "my",
    "they", "we", "you", "as", "its", "have", "has"
}

# -------------------------
# Helper functions
# -------------------------
def load_reviews(path=REVIEWS_FILE):
    """Read reviews file and return a list of non-empty lines (stripped)."""
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    return lines

def clean_text(text):
    """
    Lowercase, remove punctuation, collapse whitespace.
    Keeps words and numbers (removes punctuation like commas, periods).
    """
    text = text.lower()
    # remove punctuation using regex, keep spaces and word/number characters
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def analyze_sentiment(reviews):
    """
    Returns:
     - list of sentiment polarities (float between -1 and +1)
     - average sentiment (float)
    Uses TextBlob polarity as a simple metric.
    """
    polarities = []
    for r in reviews:
        tb = TextBlob(r)
        polarities.append(tb.sentiment.polarity)
    avg = sum(polarities) / len(polarities) if polarities else 0.0
    return polarities, avg

def get_top_keywords(reviews, top_n=TOP_N_KEYWORDS):
    """
    Very simple keyword extraction:
    - Clean reviews, split into words
    - Remove stopwords and short words (len <= 2)
    - Count frequencies and return top_n as list of (word, count)
    """
    words = []
    for r in reviews:
        cleaned = clean_text(r)
        for w in cleaned.split():
            if len(w) <= 2:
                continue
            if w in STOPWORDS:
                continue
            words.append(w)
    counts = Counter(words)
    return counts.most_common(top_n)

def generate_wordcloud(reviews, save_filename=WORDCLOUD_FILENAME):
    """Create and save a word cloud image from reviews text."""
    text = " ".join([clean_text(r) for r in reviews])
    wc = WordCloud(width=900, height=450, background_color="white").generate(text)
    # show the word cloud
    plt.figure(figsize=(12,6))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title("Word Cloud of Laptop Reviews", fontsize=14)
    plt.tight_layout()
    # save to file so you can include screenshot in README
    wc.to_file(save_filename)
    plt.show()

# -------------------------
# Main flow
# -------------------------
if __name__ == "__main__":
    print("Loading reviews...")
    reviews = load_reviews()
    print(f"Loaded {len(reviews)} reviews.\n")

    if not reviews:
        print("No reviews found in reviews.txt — please add reviews and try again.")
        exit(1)
    # 1) Sentiment analysis
    print("Analyzing sentiment (TextBlob polarity)...")
    polarities, avg_sentiment = analyze_sentiment(reviews)
    print(f"Average sentiment (polarity): {avg_sentiment:.3f}")

    # 2 Sentiment breakdown (define pos/neu/neg BEFORE using them)
    pos = sum(1 for p in polarities if p > 0.05)
    neu = sum(1 for p in polarities if -0.05 <= p <= 0.05)
    neg = sum(1 for p in polarities if p < -0.05)
    print(f"Sentiment breakdown -> Positive: {pos}, Neutral: {neu}, Negative: {neg}\n")

    # 3 Sentiment bar chart (now we can use neg/neu/pos)
    labels = ["Negative", "Neutral", "Positive"]
    values = [neg, neu, pos]
    plt.figure()
    plt.bar(labels, values)
    plt.title("Sentiment Distribution")
    plt.xlabel("Class")
    plt.ylabel("# Reviews")
    plt.tight_layout()
    plt.savefig("sentiment_bar.png")
    plt.show()

    # 4 Export per-review sentiment to CSV (uses polarities)
    with open("review_sentiment.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["review", "polarity"])
        for r, p in zip(reviews, polarities):
            writer.writerow([r, f"{p:.3f}"])
    print("Saved per-review scores to review_sentiment.csv\n")

    # 5 Keywords
    print(f"Top {TOP_N_KEYWORDS} keywords (simple frequency):")
    top_words = get_top_keywords(reviews, TOP_N_KEYWORDS)
    for word, count in top_words:
        print(f"  {word}: {count}")
    print()

    # 6 Word cloud visualization
    print("Generating word cloud (will display and save to file)...")
    generate_wordcloud(reviews)
    print(f"Word cloud saved to {WORDCLOUD_FILENAME}\n")

    # 7 PM insight
    print("Sample PM insight (auto-generated example):")
    print("  - Most frequent customer terms: " + ", ".join([w for w, _ in top_words[:5]]))
    if avg_sentiment < -0.1:
        print("  - Users are overall negative — consider urgent product fixes (battery/thermal).")
    elif avg_sentiment < 0.1:
        print("  - Mixed reviews — prioritize most common complaints in next sprint.")
    else:
        print("  - Generally positive feedback; focus on premium improvements and differentiation.")
# -------------------------
    # PM Commentary 
    # -------------------------
    print("\n--- PM Commentary ---")
    print("Customers are generally positive about laptops, with battery life, performance, and pricing as the most")
    print("frequent discussion points. While high-end laptops (gaming/creator/MacBooks) are praised for performance,")
    print("complaints about battery drains and fan noise remain. Mid-range laptops strike a balance but show sensitivity")
    print("around price. For product managers, this suggests:")
    print("  • Prioritize improving battery efficiency and thermal management.")
    print("  • Highlight performance and build quality in marketing for premium laptops.")
    print("  • Emphasize value-for-money messaging in mid-range models to capture budget-conscious buyers.")

