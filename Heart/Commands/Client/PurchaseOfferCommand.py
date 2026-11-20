import json

from DB.DatabaseHandler import DatabaseHandler
from Heart.Commands.LogicCommand import LogicCommand
from Heart.Messaging import Messaging
from Heart.Packets.Server.HomeLogic.ShopLoad import ShopInfo
from Heart.Utils.Player import Player
from gameassets.CSVreader.skins import Skins

class PurchaseOfferCommand(LogicCommand):
    def __init__(self, commandData):
        super().__init__(commandData)

    def encode(self, fields):
        LogicCommand.encode(self, fields)
        self.writeVInt(0)
        self.writeDataReference(0)
        return self.messagePayload

    def decode(self, calling_instance):
        fields = {}
        LogicCommand.decode(calling_instance, fields, False)
        fields["OfferIndex"] = calling_instance.readVInt()
        fields["PurchasedItem"] = calling_instance.readDataReference()
        fields["Unk"] = calling_instance.readDataReference()
        fields["CurrencySlot"] = calling_instance.readVInt()
        LogicCommand.parseFields(fields)

        
        LogicCommand.parseFields(fields)
        return fields

    def execute(self, calling_instance, fields):
        db = DatabaseHandler()
        player_data = json.loads(db.getPlayerEntry(calling_instance.player.ID)[2])
        #print(player_data,  "ЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯ ТУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУУТ")

        
        if fields["OfferIndex"] < 4294967295:
            update = ShopInfo().PurchaseOffer(fields,player_data,Player)
            db.updatePlayerData(update, calling_instance)
            fields["Socket"] = calling_instance.client
            fields["Command"] = {"ID": 203}
            fields["PlayerID"] = calling_instance.player.ID
            Messaging.sendMessage(24111, fields,Player)
        elif fields["OfferIndex"] == 4294967295:
            csv_id = fields["PurchasedItem"][0]
            skin_id = fields["PurchasedItem"][1]
            print("DEBUG Skin ID:", skin_id,"DEBUG CSV ID:", csv_id)
            print(fields["CurrencySlot"])
            if csv_id == 29:
                if fields["CurrencySlot"] == 0:
                    player_data["Coins"] -= int(Skins.getSkinInfoByID(fields["PurchasedItem"][1])["Coins"])
                elif fields["CurrencySlot"] == 1:
                    player_data["Gems"] -= int(Skins.getSkinInfoByID(fields["PurchasedItem"][1])["Gems"])
                elif fields["CurrencySlot"] == 2:
                    player_data["Blings"] -= int(Skins.getSkinInfoByID(fields["PurchasedItem"][1])["Blings"])
                player_data["delivery_items"] = {
                    'Boxes': []
                }
                box = {
                    'Type': 0,
                'Items': []
                }
                item = {'Amount': 1, 'DataRef': [fields["PurchasedItem"][0],fields["PurchasedItem"][1]], 'RewardID': 9}
                print(item)
                box['Type'] = 100
                box['Items'].append(item)
                            
                player_data["delivery_items"]['Boxes'].append(box)
                Player.OwnedSkins.append(skin_id)
                player_data["OwnedSkins"].append(skin_id)
            elif csv_id == 28 or csv_id == 52:
                #if fields["CurrencySlot"] == 0:
                    #player_data["Coins"] -= int(Skins.getPlayerThumbnailsInfoByID(fields["PurchasedItem"][1])["Coins"])
                if csv_id == 28:
                    if fields["CurrencySlot"] == 1:
                        player_data["Gems"] -= int(Skins.getPlayerThumbnailsInfoByID(fields["PurchasedItem"][1])["Gems"])
                    elif fields["CurrencySlot"] == 2:
                        player_data["Blings"] -= int(Skins.getPlayerThumbnailsInfoByID(fields["PurchasedItem"][1])["Blings"])
                
                    player_data["delivery_items"] = {
                        'Boxes': []
                    }
                    box = {
                        'Type': 0,
                    'Items': []
                    }
                    item = {'Amount': 1, 'DataRef': [fields["PurchasedItem"][0],fields["PurchasedItem"][1]], 'RewardID': 11}
                    print(item)
                    box['Type'] = 100
                    box['Items'].append(item)
                            
                    player_data["delivery_items"]['Boxes'].append(box)
                    Player.OwnedThumbnails.append(skin_id)
                    player_data["OwnedThumbnails"].append(skin_id)
                elif csv_id == 52:
                    if fields["CurrencySlot"] == 1:
                        player_data["Gems"] -= int(Skins.getPlayerPinsInfoByID(fields["PurchasedItem"][1])["Gems"])
                    elif fields["CurrencySlot"] == 2:
                        player_data["Blings"] -= int(Skins.getPlayerPinsInfoByID(fields["PurchasedItem"][1])["Blings"])
                    player_data["delivery_items"] = {
                        'Boxes': []
                    }
                    box = {
                        'Type': 0,
                    'Items': []
                    }
                    item = {'Amount': 1, 'DataRef': [fields["PurchasedItem"][0],fields["PurchasedItem"][1]], 'RewardID': 11}
                    print(item)
                    box['Type'] = 100
                    box['Items'].append(item)
                                                
                    player_data["delivery_items"]['Boxes'].append(box)
                    Player.OwnedPins.append(skin_id)
                    player_data["OwnedPins"].append(skin_id)
                
            db.updatePlayerData(player_data, calling_instance)
            fields["Socket"] = calling_instance.client
            fields["Command"] = {"ID": 203}
            fields["PlayerID"] = calling_instance.player.ID
            Messaging.sendMessage(24111, fields,Player)
        

    def getCommandType(self):
        return 519