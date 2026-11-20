from Heart.Messaging import Messaging
from DB.DatabaseHandler import DatabaseHandler
from Heart.Packets.PiranhaMessage import PiranhaMessage
import json
from Heart.Utils.ClientsManager import ClientsManager

class mapmakeropen(PiranhaMessage):
    def __init__(self, messageData):
        super().__init__(messageData)
        self.messageVersion = 0

    def encode(self, fields):
        pass

    def decode(self):
        fields = {}
        fields["a1"] = self.readInt()
        fields["a2"] = self.readInt()
        fields["a3"] = self.readVLong()
        fields["a4"] = self.readVLong()
        fields["a5"] = self.readVLong()
        print(fields)

    def execute(message, calling_instance, fields):
        pass

    def getMessageType(self):
        return 12541

    def getMessageVersion(self):
        return self.messageVersion