import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv('data/reviews_scored.csv')
os.makedirs('output', exist_ok=True)

# Chart 1: Average sentiment score per company
avg_score = df.groupby('company')['score'].mean().sort_values()
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(avg_score.index, avg_score.values, color=['#d9534f' if x < 0 else '#5cb85c' for x in avg_score.values])
ax.set_xlabel('Average Sentiment Score')
ax.set_title('Overall Stakeholder Sentiment by Company')
ax.axvline(0, color='black', linewidth=0.8)
plt.tight_layout()
plt.savefig('output/chart1_avg_sentiment.png', dpi=150)
plt.close()
print("Chart 1 done")

# Chart 2: Positive vs Negative vs Neutral breakdown
sentiment_counts = df.groupby(['company', 'sentiment']).size().unstack(fill_value=0)
sentiment_counts.plot(kind='bar', figsize=(9, 6), color=['#5cb85c', '#f0ad4e', '#d9534f'])
plt.title('Sentiment Breakdown by Company')
plt.xlabel('Company')
plt.ylabel('Number of Reviews')
plt.xticks(rotation=0)
plt.legend(title='Sentiment')
plt.tight_layout()
plt.savefig('output/chart2_sentiment_breakdown.png', dpi=150)
plt.close()
print("Chart 2 done")

# Chart 3: Average rating per company
avg_rating = df.groupby('company')['rating'].mean().sort_values()
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(avg_rating.index, avg_rating.values, color='#337ab7')
ax.set_ylabel('Average Rating (out of 5)')
ax.set_title('Average Employee Rating by Company')
ax.set_ylim(0, 5)
for i, v in enumerate(avg_rating.values):
    ax.text(i, v + 0.05, f'{v:.2f}', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('output/chart3_avg_rating.png', dpi=150)
plt.close()
print("Chart 3 done")

print("\nAll charts saved to output folder!")