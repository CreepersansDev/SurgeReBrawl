import json

from Heart.Commands.LogicCommand import LogicCommand
from Heart.Messaging import Messaging
from DB.DatabaseHandler import DatabaseHandler
from Heart.Utils.Player import Player
from gameassets.CSVreader.Brawlers import Brawlers
from gameassets.CSVreader.skins import Skins

class LogicSelectSkinCommand(LogicCommand):
    def __init__(self, commandData):
        super().__init__(commandData)

    def encode(self, fields):
        LogicCommand.encode(self, fields)
        return self.messagePayload

    def decode(self, calling_instance):
        fields = {}
        LogicCommand.decode(calling_instance, fields, False)
        fields["SkinId"] = calling_instance.readDataReference()
        fields["Unk2"] = calling_instance.readVInt()
        LogicCommand.parseFields(fields)
        print(fields)
        return fields

    def execute(self, calling_instance, fields):
        db = DatabaseHandler()
        player_data = json.loads(db.getPlayerEntry(calling_instance.player.ID)[2])
        skinId = fields["SkinId"]
        
        nameskin = Skins.getSkinInfoByID(skinId[1])["Skin"]
        skinconfid = Skins.getSkinBrawlerByName(nameskin)
        brawlers_name = Skins.getSkinConfInfoByID(skinconfid)
        brawler_id = Brawlers.getBrawlerIdByName(brawlers_name['Brawler'])

        Player.SelectedSkins[brawler_id]["skinID"] = skinId[1]
        player_data["SelectedSkins"] = Player.SelectedSkins
        #print(player_data)
        db.updatePlayerData(player_data, calling_instance)
        #print(Player.SelectedSkins)
    def getCommandType(self):
        return 506