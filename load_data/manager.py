from load_data.elastic_service import ElasticService
from load_data.load_csv import LoadCsv


class Management:

    def __init__(self):
        self.ec = ElasticService()


    def load_data(self):

        #creating index
        self. ec.create_index()
        #load the csv
        loader = LoadCsv("../ data/tweets_injected 3.csv")
        #get the dictionary
        doc = loader.load_csv()
        #insert data
        self.ec.load_to_elastic(doc,100)



    @staticmethod
    def get_mapping_project():
        mapping = {
            "mappings": {
                "properties": {
                    "TweetID": {
                        "type": "keyword"
                    },
                    "CreateDate": {
                        "type": "date",
                        "format": "yyyy-MM-dd HH:mm:ss"
                    },
                    "Antisemitic": {
                        "type": "integer"
                    },
                    "text": {
                        "type": "text",
                        "fields": {
                            "keyword": {"type": "keyword"}
                        }
                    },
                    "sentiment_label": {
                        "type": "text"
                    },
                    "sentiment_score": {
                        "type": "text"
                    },
                    "weapons": {
                        "type": "keyword"
                    }
                }
            }
        }
        return mapping



