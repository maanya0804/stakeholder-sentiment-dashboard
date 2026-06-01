import pandas as pd

df = pd.read_csv('data/reviews_scored.csv')

companies = df['company'].unique()

brief = """
================================================
  STAKEHOLDER SENTIMENT INTELLIGENCE BRIEF
  Prepared by: Maanya Saikia
  Methodology: VADER Sentiment Analysis
  Data Source: AmbitionBox Employee Reviews
================================================

EXECUTIVE SUMMARY
-----------------
This brief analyses employee sentiment across three major Indian corporates —
Infosys, ICICI Bank, and Tata Steel — based on a sample of 150 reviews.
Findings are intended to surface experience gaps and inform stakeholder
engagement strategy.

"""

for company in companies:
    subset = df[df['company'] == company]
    total = len(subset)
    avg_score = subset['score'].mean()
    avg_rating = subset['rating'].mean()
    pos = len(subset[subset['sentiment'] == 'Positive'])
    neg = len(subset[subset['sentiment'] == 'Negative'])
    neu = len(subset[subset['sentiment'] == 'Neutral'])

    pos_reviews = subset[subset['sentiment'] == 'Positive']['review_text'].head(2).tolist()
    neg_reviews = subset[subset['sentiment'] == 'Negative']['review_text'].head(2).tolist()

    brief += f"""
================================================
  {company.upper()}
================================================
  Reviews Analysed : {total}
  Avg Rating       : {avg_rating:.2f} / 5.0
  Avg Sentiment    : {avg_score:.3f} (-1 negative to +1 positive)
  Positive Reviews : {pos} ({100*pos//total}%)
  Neutral Reviews  : {neu} ({100*neu//total}%)
  Negative Reviews : {neg} ({100*neg//total}%)

WHAT EMPLOYEES APPRECIATE:
"""
    for r in pos_reviews:
        brief += f"  + {str(r)[:120]}\n"

    brief += "\nWHAT NEEDS ATTENTION:\n"
    for r in neg_reviews:
        brief += f"  - {str(r)[:120]}\n"

    if avg_score >= 0.1:
        signal = "POSITIVE — employees broadly report satisfactory experience."
    elif avg_score <= -0.1:
        signal = "NEGATIVE — significant dissatisfaction detected. Engagement risk flagged."
    else:
        signal = "MIXED — moderate sentiment with notable variance across themes."

    brief += f"""
ANALYST SIGNAL:
  {signal}

RECOMMENDED CXO ACTION:
  Review top negative themes for immediate stakeholder engagement priority.
  High positive sentiment areas can be leveraged in employer branding.

"""

# Save brief
with open('output/stakeholder_brief.txt', 'w', encoding='utf-8') as f:
    f.write(brief)

print(brief)
print("\nBrief saved to output/stakeholder_brief.txt")