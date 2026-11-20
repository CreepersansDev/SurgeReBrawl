import json

from DB.DatabaseHandler import DatabaseHandler
from Heart.Commands.LogicCommand import LogicCommand
from Heart.Messaging import Messaging
from Heart.Packets.Server.HomeLogic.ShopLoad import ShopInfo
from Heart.Utils.Player import Player
from CSVreader.Brawlers import Brawlers

class LevelUpCommand(LogicCommand):
    def __init__(self, commandData):
        super().__init__(commandData)

    def encode(self, fields):
        LogicCommand.encode(self, fields)
        return self.messagePayload

    def decode(self, calling_instance):
        fields = {}
        LogicCommand.decode(calling_instance, fields, False)
        fields["Brawler"] = calling_instance.readDataReference()
        fields["Unk2"] = calling_instance.readBoolean()
        LogicCommand.parseFields(fields)

        
        LogicCommand.parseFields(fields)
        return fields

    def execute(self, calling_instance, fields):
        print(fields)
        db = DatabaseHandler()
        player_data = json.loads(db.getPlayerEntry(calling_instance.player.ID)[2])
        CostPowerPoints = [20, 30, 50, 80, 130, 210, 340, 550, 890, 1440]
        CostCoins = [20, 35, 75, 140, 290, 480, 800, 1250, 1875, 2800]
        FixBrawlerLineCount = Brawlers.getBrawlerId(fields["Brawler"][1])
        brawlerLvl = player_data["OwnedBrawlers"][str(FixBrawlerLineCount)]['PowerLevel']
        print(brawlerLvl)
        player_data["Coins"] -= CostPowerPoints[int(brawlerLvl)-1]
        player_data["PowerPoints"] -= CostCoins[int(brawlerLvl)-1]
        Player.OwnedBrawlers["OwnedBrawlers"][FixBrawlerLineCount]['PowerLevel'] += 1
        brawlerLvl += 1 
        #todo херня