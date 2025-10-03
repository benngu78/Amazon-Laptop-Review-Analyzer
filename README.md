# Amazon Laptop Review Analyzer  

Turning customer reviews into **product insights** using Python and NLP.  

A Python project that analyzes Amazon-style **laptop reviews** to uncover customer sentiment, top keywords, and product insights.  

This project demonstrates how unstructured customer feedback can be transformed into **data-driven insights** — the type of analysis Product Managers and Business Analysts use to guide feature prioritization, customer satisfaction tracking, and roadmap decisions.  

---

## Features  
- Load customer reviews from `reviews.txt`.  
- Perform **sentiment analysis** (positive, neutral, negative classification).  
- Extract **top keywords** to identify recurring themes.  
- Generate a **word cloud visualization** to highlight frequent customer terms.  
- Provide **actionable insights** to inform product management decisions.  

---

## Project Structure  
- `AmazonAnalyzer.py` → main Python script (analysis pipeline).  
- `reviews.txt` → input dataset (~50 laptop reviews across categories: budget, mid-range, gaming, and MacBooks).  
- `wordcloud.png` → word cloud visualization of top terms.  
- `sentiment_bar.png` → sentiment distribution bar chart.  
- `review_sentiment.csv` → exported per-review sentiment scores.  

---

## Getting Started  

1. **Install dependencies**:  
   ```bash
   pip install textblob matplotlib wordcloud


2. **Run the Script**:
py .\AmazonAnalyzer.py
---

## Example Output  

- **Average Sentiment (polarity):** ~0.20 → *Generally Positive*  
- **Sentiment Breakdown:** Positive: 32, Neutral: 9, Negative: 9  
- **Top Keywords:** battery, performance, price, screen, keyboard  

**Word Cloud:**  
![Word Cloud](wordcloud.png)  

**Sentiment Distribution:**  
![Sentiment Distribution](sentiment_bar.png)  

---

## Insights  

- **Battery life** appears as the top recurring issue; improvements here could have the highest impact on customer satisfaction.  
- **Performance** and **keyboard quality** are strong differentiators and should be emphasized in marketing.  
- **Price sensitivity** is visible in mid-range devices, suggesting a need for clearer value communication.  

---

## Skills Demonstrated  
- Data cleaning and preprocessing (Python, regex).  
- Text analysis and natural language processing (TextBlob).  
- Data visualization (matplotlib, WordCloud).  
- Turning qualitative customer feedback into **quantitative, business-relevant insights**.  

---

## Why This Matters for Product Management  
This project illustrates the ability to:  
- **Listen to the customer** at scale by analyzing reviews.  
- **Identify pain points and strengths** through sentiment and keyword extraction.  
- **Communicate insights visually** to support product and business decisions.  
