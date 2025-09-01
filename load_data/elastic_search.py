from elasticsearch import Elasticsearch

class ElasticSearch:

    def __init__(self, index_name, host='http://localhost:9200'):
        self.es = Elasticsearch(host)
        self.INDEX_NAME = index_name



    def create_index(self, mapping: dict):
        if self.es.indices.exists(index=self.INDEX_NAME):
            print(f"Index '{self.INDEX_NAME}' already exists")
        else:
            self.es.indices.create(index=self.INDEX_NAME, body=mapping)
            print(f"Index '{self.INDEX_NAME}' created")


    def insert(self,dic:dict):
        for d in dic:
            self.es.index(index=self.INDEX_NAME, document=d)
            print("data send")





    #this function is use for a fast way
    # def insert_data(self,doc:dict):
    #     from elasticsearch.helpers import bulk
    #
    #     actions = [
    #         {
    #             "_index": index_name,
    #             "_source": doc
    #         }
    #         for doc in docs
    #     ]
    #
    #     bulk(es, actions)



