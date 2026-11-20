import json

class JsonLoadData:
    ShopData = None
    ShopSet = None
    EventsData = None
    QuestsData = None
    ServerConfig = None

    def Preload():
        JsonLoadData.ShopData = json.loads(open("JsonHandler/Shop.json", 'r', encoding='utf-8').read())
        JsonLoadData.ShopSet = json.loads(open("JsonHandler/ShopSet.json", 'r', encoding='utf-8').read())
        
        #JsonLoadData.EventsData = json.loads(open("JsonHandler/Events.json", 'r', encoding='utf-8').read())
        #JsonLoadData.QuestsData = json.loads(open("JsonHandler/Quests.json", 'r', encoding='utf-8').read())

    def LoginPreLoad():
        JsonLoadData.ServerConfig = json.loads(open("JsonHandler/ServerConfig.json", 'r', encoding='utf-8').read())