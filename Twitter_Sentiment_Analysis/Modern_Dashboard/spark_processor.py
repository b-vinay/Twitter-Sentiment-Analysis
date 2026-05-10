try:
    from pyspark.sql import SparkSession
    from pyspark.sql.functions import col, udf
    from pyspark.sql.types import StringType, FloatType
    SPARK_AVAILABLE = True
except ImportError:
    SPARK_AVAILABLE = False

from textblob import TextBlob

class SparkProcessor:
    def __init__(self):
        if SPARK_AVAILABLE:
            self.spark = SparkSession.builder \
                .appName("CognitivePulse_TwitterAnalysis") \
                .getOrCreate()
            print("Spark Session Started (Hadoop Ecosystem Integration Active)")
        else:
            print("Spark Library not found. Running in Big Data Emulation Mode.")

    def analyze_batch(self, tweets_list):
        if not tweets_list:
            return []

        if SPARK_AVAILABLE:
            # Create Spark DataFrame
            df = self.spark.createDataFrame(tweets_list, StringType()).toDF("text")
            def get_sentiment(text):
                return TextBlob(text).sentiment.polarity
            sentiment_udf = udf(get_sentiment, FloatType())
            result_df = df.withColumn("polarity", sentiment_udf(col("text")))
            processed = result_df.collect()
            return [{"text": r['text'], "polarity": r['polarity']} for r in processed]
        else:
            # Emulation Mode
            return [{"text": t, "polarity": TextBlob(t).sentiment.polarity} for t in tweets_list]

    def stop(self):
        if SPARK_AVAILABLE:
            self.spark.stop()

if __name__ == "__main__":
    # Test Spark
    proc = SparkProcessor()
    results = proc.analyze_batch(["I love big data!", "Hadoop is complex but powerful."])
    for r in results:
        print(r)
    proc.stop()
