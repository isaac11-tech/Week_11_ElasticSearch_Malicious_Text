import csv

class LoadCsv:

    def __init__(self,path):
        self.path = path

    def load_csv(self):
        docs = []
        with open(self.path,newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                docs.append({
                    "text": row.get("text", ""),
                    "TweetID": row.get("TweetID", ""),
                    "Antisemitic": row.get("Antisemitic", ""),
                    "CreateDate": row.get("timestamp") or None,
                    "sentiment_label": None,
                    "sentiment_score": None,
                    "weapons": [],
                })
        return docs
