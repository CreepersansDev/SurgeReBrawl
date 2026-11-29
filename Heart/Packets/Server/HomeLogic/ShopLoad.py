
from DB.DatabaseHandler import DatabaseHandler
from JsonHandler.JsonHandler import JsonLoadData


class ShopInfo():

    def encode(self,player):
        ShopOffers = JsonLoadData.ShopData
        self.writeVInt(len(ShopOffers)) # Shop Offers
        for step, i in enumerate(ShopOffers):
            offer_id = str(i["SpecialOfferID"])

            if offer_id not in player.PurchaseOffers:
                player.PurchaseOffers[offer_id] = False
        
            self.writeVInt(len(i["rewards"])) # RewardCount
            for reward in i["rewards"]:
                self.writeVInt(reward["ItemType"])  # ItemType
                self.writeVInt(reward["Amount"]) # Amount
                self.writeDataReference(reward["CsvID"][0],reward["CsvID"][1])  # CsvID
                self.writeVInt(reward["ExtraID"]) # SkinID
            self.writeVInt(i["Currency"]) # Currency(0-Gems, 1-Gold, 3-StarpoInts)
            self.writeVInt(i["Cost"]) # Cost
            self.writeVInt(i["TimeLeft"]) # Time
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeBoolean(player.PurchaseOffers[str(i["SpecialOfferID"])])
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeBoolean(i["DailyOffer"]) # Daily Offer
            self.writeVInt(i["OldPrice"]) # Old price
            self.writeString(i["OfferText"]) # Text
            self.writeVInt(0)
            self.writeBoolean(i["OpenMenu"]) # If True offer open on menu
            self.writeString(i["Background"]) # Background
            self.writeVInt(0)
            self.writeBoolean(False) # This purchase is already being processed
            self.writeVInt(i["TypeBenefit"]) # Type Benefit None\More\Sale
            self.writeVInt(i["Benefit"]) # Benefit
            self.writeString()
            self.writeBoolean(i["OneTimeOffer"]) # One time offer
            self.writeBoolean(False) # Claimed player.PurchaseOffers[str(i["SpecialOfferID"])]
            self.writeDataReference(i["ShopPanelLayouts"][0], i["ShopPanelLayouts"][1]) #ShopPanelLayouts
            self.writeDataReference(i["ShopStyleSet"][0], i["ShopStyleSet"][1])#ShopStyleSet
            self.writeBoolean(True)
            self.writeBoolean(True)
            self.writeBoolean(True)
            self.writeVInt(16)
            self.writeVInt(122)
            self.writeVInt(24)
            self.writeBoolean(False)
            self.writeBoolean(False)
            self.writeVInt(2)
            self.writeVInt(i["TimeToGet"]) #доступно через (время)
            self.writeBoolean(i["GiftMode"]) #подарки 
            self.writeVInt(i["Day"]) #Day
            
            self.writeVInt(i["OfferMode"]) #Mode(0- Default, 1 - Gift)
            self.writeVInt(0) #Purchased(Gift offer)
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeBoolean(False)
            self.writeBoolean(False)
        #print("награда работает",player.PurchaseOffers[i["SpecialOfferID"]])
        print("награда работает",player.PurchaseOffers[str(i["SpecialOfferID"])])
        #print("награда работает",player.PurchaseOffers[int(i["SpecialOfferID"])])
        print(player.PurchaseOffers)
    def PurchaseOffer(self,fields,player_data,player):
        ShopOffers = JsonLoadData.ShopData
        for step,offer in enumerate(ShopOffers):

            if fields["OfferIndex"] == step:
                if offer["Currency"] == 0:
                    player_data["Gems"] -= offer["Cost"]
                elif offer["Currency"] == 1:
                    player_data["Coins"] -= offer["Cost"]
                player_data["delivery_items"] = {
                            'Boxes': []
                        }
                for i in offer["rewards"]:
                    print(i)
                    
                    box = {
                            'Type': 0,
                        'Items': []
                        }
                    if i["ItemType"] == 16:
                        item = {'Amount': i["Amount"], 'DataRef': i["CsvID"], 'RewardID': 8}
                        box['Items'].append(item)
                        player_data["Gems"] += i["Amount"]
                        player.Gems += i["Amount"]
                    
                    if i["ItemType"] == 1:
                        item = {'Amount': i["Amount"], 'DataRef': i["CsvID"], 'RewardID': 7}
                        box['Items'].append(item)
                        player_data["Coins"] += i["Amount"]
                        player.Coins += i["Amount"]
                    if i["ItemType"] == 4:
                        item = {'Amount': i["Amount"], 'DataRef': [29,i["ExtraID"]], 'RewardID': 9}
                        box['Items'].append(item)
                        player.OwnedSkins.append(i["ExtraID"])
                        player_data["OwnedSkins"].append(i["ExtraID"])
                    if i["ItemType"] == 19:
                        item = {'Amount': i["Amount"], 'DataRef': [52,i["ExtraID"]], 'RewardID': 11}
                        box['Items'].append(item)
                        player.OwnedPins.append(i["ExtraID"])
                        player_data["OwnedPins"].append(i["ExtraID"])
                    if i["ItemType"] == 25:
                        item = {'Amount': i["Amount"], 'DataRef': [28,i["ExtraID"]], 'RewardID': 11}
                        box['Items'].append(item)
                        player.OwnedThumbnails.append(i["ExtraID"])
                        player_data["OwnedThumbnails"].append(i["ExtraID"])
                    if i["ItemType"] == 35:
                        item = {'Amount': i["Amount"], 'DataRef': [68,i["ExtraID"]], 'RewardID': 11}
                        box['Items'].append(item)
                        player.OwnedSprays.append(i["ExtraID"])
                        player_data["OwnedSprays"].append(i["ExtraID"])
                    if i["ItemType"] == 41:
                        item = {'Amount': i["Amount"], 'DataRef': i["CsvID"], 'RewardID': 24}
                        box['Items'].append(item)
                        player_data["PowerPoints"] += i["Amount"]
                        player.PowerPoints += i["Amount"]
                    if i["ItemType"] == 45:
                        item = {'Amount': i["Amount"], 'DataRef': i["CsvID"], 'RewardID': 25}
                        box['Items'].append(item)
                        player_data["Blings"] += i["Amount"]
                        player.Blings += i["Amount"]
                    if i["ItemType"] == 3: # НЕ ТРОГАТЬ ДАННЫЙ ИНСТРУМЕНТАРИЙ
                        item = {'Amount': i["Amount"], 'DataRef': i["CsvID"], 'RewardID': 1}
                        box['Items'].append(item)
                        
                        
                        brawler_id = int(i["CsvID"][1])
                        brawler_data = {'CardID': 0, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': int(i["Amount"])}


                        player_data["OwnedBrawlers"][str(brawler_id)] = brawler_data
                        player_data["OwnedBrawlers"] = dict(
                        sorted(player_data["OwnedBrawlers"].items(), key=lambda x: int(x[0]))
                        )
                        #player.OwnedBrawlers[brawler_id] = player_data["OwnedBrawlers"]
                        """player.OwnedBrawlers = dict(
                        sorted(player_data["OwnedBrawlers"].items(), key=lambda x: int(x[0]))
                        )"""

                        print(i["CsvID"][1])
                        print("один боец: ",player_data["OwnedBrawlers"][str(i["CsvID"][1])])
                        print("весь словарь: ",player_data["OwnedBrawlers"])
                        


                    box['Type'] = 100
                    player_data["delivery_items"]['Boxes'].append(box)    
                offer_id = str(offer["SpecialOfferID"])
                player_data["PurchaseOffers"][offer_id] = True
                player.PurchaseOffers[offer_id] = True

                print("Куплено:", player.PurchaseOffers.get(offer_id, False))
                print("Тип ID:", offer["rewards"])
                print("Весь словарь:", player_data["PurchaseOffers"])

        return player_data
        
        
        
        
        """player_data["Gems"] -= 0
                    player_data["delivery_items"] = {
                        'Boxes': []
                    }
                    box = {
                        'Type': 0,
                    'Items': []
                    }
                    item = {'Amount': 1, 'DataRef': [16, 0], 'RewardID': 1}
                    box['Type'] = 100
                    box['Items'].append(item)
                    player_data["delivery_items"]['Boxes'].append(box)
                    print(player_data)
                    db.updatePlayerData(player_data, calling_instance)
                    fields["Socket"] = calling_instance.client
                    fields["Command"] = {"ID": 203}
                    fields["PlayerID"] = calling_instance.player.ID
                    Messaging.sendMessage(24111, fields,Player)"""