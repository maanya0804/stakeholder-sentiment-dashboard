import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Load the data
df = pd.read_csv('data/reviews.csv', encoding='utf-8-sig')

# Clean up column names
df.columns = df.columns.str.strip().str.lower()
df = df.dropna(subset=['review_text'])

# Set up VADER
analyzer = SentimentIntensityAnalyzer()

# Score every review
def get_sentiment(text):
    score = analyzer.polarity_scores(str(text))
    compound = score['compound']
    if compound >= 0.05:
        return compound, 'Positive'
    elif compound <= -0.05:
        return compound, 'Negative'
    else:
        return compound, 'Neutral'

df['score'], df['sentiment'] = zip(*df['review_text'].map(get_sentiment))

# Save scored data
df.to_csv('data/reviews_scored.csv', index=False)

print("Done! Here's a summary:")
print(df.groupby(['company', 'sentiment']).size())