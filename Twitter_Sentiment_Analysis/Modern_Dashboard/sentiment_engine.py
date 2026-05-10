import re
import json
import os
from datetime import datetime, timedelta
import random
from textblob import TextBlob

# Mock Corpus of Tweets
RAW_TWEETS = [
    "AI is completely revolutionizing the way we work! So amazing. #AI #Tech",
    "I am so frustrated with this new software update, it crashes constantly. #Bugs #Software",
    "Just learned how to use Python. It's okay, nothing special. #Python #Coding",
    "Absolutely loving the new features in the latest release! Incredible. #Update #Tech",
    "The customer service was terrible. I waited for hours and got no help. #CustomerService #Fail",
    "Machine learning models are getting faster but still take time to train. #MachineLearning #AI",
    "What a brilliant presentation on big data analytics! #BigData #Analytics",
    "This is the worst experience I've had with technology. #TechFail",
    "Big data is just a buzzword, I don't see the real value. #BigData",
    "Wow, the sentiment analysis project works perfectly. Great job! #NLP #DataScience",
    "I hate it when my code doesn't compile on the first try. #CodingLife #Bugs",
    "The weather today is neutral, much like my feelings about this API. #API #Dev",
    "Can't believe how easy it is to use TextBlob. Fantastic library. #Python #NLP",
    "I'm feeling very anxious about the upcoming database migration. #Database #DevOps",
    "The query executed in 1.4 seconds. Acceptable. #SQL #Database",
    "Plotly makes data visualization so beautiful and interactive! #DataViz #Plotly",
    "The server went down again. This is getting ridiculous. #ServerDown #DevOps",
    "I'm absolutely delighted with the speed of this new Kafka cluster. #Kafka #BigData",
    "Just reading some documentation. It is what it is. #Docs #Coding",
    "Why does everything have to be so complicated? Very disappointed. #Tech"
]

# Define common English stopwords
STOPWORDS = set([
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", 
    "yourself", "yourselves", "he", "him", "his", "himself", "she", "her", "hers", 
    "herself", "it", "its", "itself", "they", "them", "their", "theirs", "themselves", 
    "what", "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", 
    "was", "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", 
    "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", 
    "while", "of", "at", "by", "for", "with", "about", "against", "between", "into", 
    "through", "during", "before", "after", "above", "below", "to", "from", "up", "down", 
    "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", "here", 
    "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", 
    "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so", 
    "than", "too", "very", "s", "t", "can", "will", "just", "don", "should", "now", "http", "https"
])

def clean_tweet(tweet):
    # Remove special characters, links, etc.
    cleaned = ' '.join(re.sub("(@[A-Za-z0-9]+)|([^0-9A-Za-z \t])|(\w+:\/\/\S+)", " ", tweet).split())
    # Remove stopwords and lowercase
    words = cleaned.lower().split()
    words = [w for w in words if w not in STOPWORDS and len(w) > 2]
    return ' '.join(words)

def extract_keywords(tweets):
    all_words = {}
    for tweet in tweets:
        words = clean_tweet(tweet['text']).split()
        for w in words:
            all_words[w] = all_words.get(w, 0) + 1
    
    # Sort and take top 30 for word cloud
    sorted_words = sorted(all_words.items(), key=lambda x: x[1], reverse=True)[:30]
    return [{"text": w, "size": count} for w, count in sorted_words]

def analyze_sentiments(tweets):
    print("Executing NLP Sentiment Analysis...")
    results = []
    
    sentiment_counts = {"Positive": 0, "Negative": 0, "Neutral": 0}
    timeline = []
    hashtags = {}
    
    for tweet in tweets:
        cleaned = clean_tweet(tweet['text'])
        analysis = TextBlob(cleaned)
        polarity = analysis.sentiment.polarity
        
        if polarity > 0.05:
            label = "Positive"
        elif polarity < -0.05:
            label = "Negative"
        else:
            label = "Neutral"
            
        sentiment_counts[label] += 1
        
        # Extract hashtags
        found_hashtags = re.findall(r"#(\w+)", tweet['text'])
        for h in found_hashtags:
            h_lower = h.lower()
            hashtags[h_lower] = hashtags.get(h_lower, 0) + 1

        results.append({
            "original": tweet['text'],
            "polarity": round(polarity, 3),
            "label": label,
            "time": tweet['timestamp'],
            "hashtags": found_hashtags
        })
        
        timeline.append({"time": tweet['timestamp'], "polarity": round(polarity, 3)})
        
    # Sort for top positive and negative
    sorted_results = sorted(results, key=lambda x: x["polarity"], reverse=True)
    top_positive = [r for r in sorted_results if r["polarity"] > 0.2][:5]
    top_negative = [r for r in sorted_results[::-1] if r["polarity"] < -0.2][:5]
    
    # Sort hashtags by frequency
    trending_hashtags = sorted(hashtags.items(), key=lambda x: x[1], reverse=True)[:10]
    trending_hashtags = [{"tag": tag, "count": count} for tag, count in trending_hashtags]

    # Keyword extraction for word cloud
    keywords = extract_keywords(tweets)

    # Dummy Model Metrics for demonstration
    metrics = {
        "accuracy": 0.842,
        "precision": 0.815,
        "recall": 0.829,
        "f1_score": 0.822
    }

    return sentiment_counts, timeline, results, trending_hashtags, top_positive, top_negative, keywords, metrics

def export_pipeline(counts, timeline, details, hashtags, top_pos, top_neg, keywords, metrics):
    print("Exporting data to JSON for Dashboard...")
    output_dir = "ui"
    os.makedirs(output_dir, exist_ok=True)
    
    # We will sample the timeline to group by hour for cleaner charts
    hourly_data = {}
    for item in timeline:
        dt = datetime.fromisoformat(item["time"])
        hour_key = dt.strftime("%Y-%m-%d %H:00")
        if hour_key not in hourly_data:
            hourly_data[hour_key] = {"sum": 0, "count": 0}
        hourly_data[hour_key]["sum"] += item["polarity"]
        hourly_data[hour_key]["count"] += 1
        
    formatted_ts = []
    for k in sorted(hourly_data.keys()):
        formatted_ts.append({
            "hour": k[-5:], # Just keep HH:00
            "avg_polarity": round(hourly_data[k]["sum"] / hourly_data[k]["count"], 3)
        })

    payload = {
        "metadata": {
            "total_analyzed": sum(counts.values()),
            "generated_at": datetime.now().isoformat(),
            "metrics": metrics
        },
        "distribution": counts,
        "timeline": formatted_ts,
        "sample_tweets": details[:10],
        "trending_hashtags": hashtags,
        "top_positive": top_pos,
        "top_negative": top_neg,
        "keywords": keywords
    }
    
    with open(f"{output_dir}/sentiment_data.json", "w") as f:
        json.dump(payload, f, indent=4)
        
    print(f"Data successfully exported to {output_dir}/sentiment_data.json!")

if __name__ == "__main__":
    stream = generate_simulated_stream(300)
    counts, timeline, details, hashtags, top_pos, top_neg, keywords, metrics = analyze_sentiments(stream)
    export_pipeline(counts, timeline, details, hashtags, top_pos, top_neg, keywords, metrics)
