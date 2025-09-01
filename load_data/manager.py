from load_data.elastic_search import ElasticSearch
from load_data.load_csv import LoadCsv


class Management:

    def __init__(self):
        self.ec = ec = ElasticSearch("tweet")


    def load_data(self):
        #get the mapping for the data
        m = Management.get_mapping_project()
        #creating index
        self. ec.create_index(m)
        #load the csv
        loader = LoadCsv("../ data/tweets_injected 3.csv")
        #get the dictionary
        dic = loader.load_csv()
        #insert data
        self.ec.insert(dic)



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



