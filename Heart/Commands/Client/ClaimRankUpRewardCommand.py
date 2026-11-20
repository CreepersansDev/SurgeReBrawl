import json

from DB.DatabaseHandler import DatabaseHandler
from Heart.Commands.LogicCommand import LogicCommand
from Heart.Messaging import Messaging
from Heart.Packets.Server.HomeLogic.ShopLoad import ShopInfo
from Heart.Utils.Player import Player
from gameassets.CSVreader.skins import Skins

class ClaimRankUpRewardCommand(LogicCommand):
    def __init__(self, commandData):
        super().__init__(commandData)

    def encode(self, fields):
        LogicCommand.encode(self, fields)
        return self.messagePayload

    def decode(self, calling_instance):
        fields = {}
        LogicCommand.decode(calling_instance, fields, False)
        fields["FreeOrPaidRoad"] = calling_instance.readVInt()
        fields["Unk2"] = calling_instance.readDataReference()
        fields["SeasonOrXd"] = calling_instance.readVInt()
        fields["RewardId"] = calling_instance.readVInt()
        LogicCommand.parseFields(fields)

        
        LogicCommand.parseFields(fields)
        return fields

    def execute(self, calling_instance, fields):
        print(fields)