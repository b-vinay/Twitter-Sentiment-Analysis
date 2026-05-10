# Twitter-Sentiment-Analysis
This project is a real-time Twitter sentiment analysis system built using Big Data technologies and NLP techniques. It collects live tweets through the Twitter API, processes them using a distributed data pipeline, and classifies sentiments into positive, negative, or neutral.


Project Title

**Twitter Sentiment Analysis using Big Data Analytics**


1. Project Overview

Twitter Sentiment Analysis is a real-time big data analytics project designed to collect, process, analyze, and visualize tweets from social media. The main goal of this system is to determine whether tweets express positive, negative, or neutral opinions.

This project uses natural language processing (NLP), real-time data streaming, and big data processing techniques to analyze public opinion on trending topics such as technology, cryptocurrency, software, and current events.

The system continuously fetches tweets, processes the text, removes unwanted symbols/noise, performs sentiment analysis, and displays results through an interactive dashboard.

2. Problem Statement

Social media platforms generate massive amounts of unstructured text data every second. Organizations and researchers need automated systems to analyze this data and understand public sentiment.

Manual analysis of millions of tweets is impossible. Therefore, this project solves the problem by building an automated sentiment analysis platform using big data technologies.

3. Objectives

The main objectives of this project are:

Collect tweets in real time
Clean and preprocess tweet text
Perform sentiment classification
Identify trending hashtags and keywords
Generate sentiment statistics and visual reports
Export analyzed data for further analysis
4. Technologies Used
Python — Core development language
FastAPI — Backend API development
Apache Spark — Large-scale data processing
TextBlob — Sentiment analysis
Twitter API — Tweet collection
JSON / CSV — Data storage and export

Based on your implementation code:

5. System Architecture

The project follows this workflow:

Step 1: Data Collection

Tweets are collected from Twitter APIs using predefined trending topics such as:

AI
Tech
Crypto
Breaking News
Software

If real tweets are unavailable, the system uses simulated realistic tweets.

Step 2: Data Cleaning

Raw tweet text is cleaned by:

Removing usernames (@mentions)
Removing URLs
Removing special characters
Converting text to lowercase
Removing stop words

Example:

Input:

"@user Bitcoin is amazing! 🚀 #Crypto"

Output:

"bitcoin amazing crypto"

Implemented in your clean_text() function.

Step 3: Sentiment Analysis

The project uses TextBlob polarity scoring:

Polarity > 0.05 → Positive
Polarity < -0.05 → Negative
Otherwise → Neutral

Example:

Tweet:

"FastAPI is lightning fast!"

Result:

Polarity = Positive

This logic is implemented in update_json_data().

Step 4: Big Data Processing

Using Apache Spark, the project can process large-scale tweet datasets efficiently for:

Distributed data processing
Real-time analytics
Large dataset handling

Spark is initialized in your backend code.

Step 5: Real-Time Dashboard

The system stores results in JSON format and updates:

Total tweets analyzed
Sentiment distribution
Trending hashtags
Top positive tweets
Top negative tweets
Keyword frequency
Timeline analysis
6. Features of Your Project

Your project includes:

Real-time Tweet Streaming

The application continuously fetches tweets every 5 seconds.

Sentiment Classification

Classifies tweets into:

Positive
Negative
Neutral
Hashtag Analysis

Detects popular hashtags.

Example:

#AI
#Tech
#Crypto
Keyword Extraction

Finds frequently used meaningful words.

CSV Export

Allows exporting analyzed tweets for reporting.

REST APIs

Built using FastAPI:

Examples:

/api/analyze
/api/export
/api/export-csv

Implemented in your backend file.

7. Output Generated

The system generates:

Sentiment Distribution

Example:

Positive: 150
Negative: 120
Neutral: 30
Performance Metrics

The system stores:

Accuracy = 84.2%
Precision = 81.5%
Recall = 82.9%
F1 Score = 82.2%

From your code implementation.

8. Applications

This project can be used in:

Brand reputation analysis
Product feedback analysis
Political sentiment analysis
Stock market trend analysis
Customer review analysis
Social media monitoring
9. Advantages
Real-time processing
Handles large-scale data
Automated sentiment detection
Scalable architecture
Easy data visualization
10. Future Enhancements

Possible improvements:

Deep learning models like LSTM/BERT
Multilingual tweet analysis
Fake news detection
Emotion detection
Real-time cloud deployment
