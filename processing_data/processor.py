from load_data.elastic_service import ElasticService
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

class Processor:

    def __init__(self,es_conn):
        self.es = es_conn
        nltk.download("vader_lexicon", quiet=True)
        self.sia = SentimentIntensityAnalyzer()

    def sentiment_processing(self):
        docs = self.es.search({"match_all": {}}, size=1000)
        for doc in docs:
            text = doc["_source"]["text"]
            score = self.sia.polarity_scores(text)["compound"]

            if score < -0.05:
                sentiment_label = "negative"
            elif score > 0.05:
                sentiment_label = "positive"
            else:
                sentiment_label = "neutral"

            self.es.update_doc(
                doc_id=doc["_id"],
                body={"doc": {"sentiment_label": sentiment_label, "sentiment_score": score}}
            )
        print("Sentiments added to documents!")
