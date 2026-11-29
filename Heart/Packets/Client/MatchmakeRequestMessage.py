import time

from Heart.Messaging import Messaging

from Heart.Packets.PiranhaMessage import PiranhaMessage


class MatchmakeRequestMessage(PiranhaMessage):
    def __init__(self, messageData):
        super().__init__(messageData)
        self.messageVersion = 0

    def encode(self, fields):
        pass

    def decode(self):
        fields = {}
        fields["xd"] = self.readVInt()
        fields["Brawler"] = self.readDataReference()
        fields["EventSlot"] = self.readVInt()
        fields["xd4"] = self.readVInt()
        for i in range(fields["xd4"]):
            fields["Brawler12"] = self.readDataReference()
        fields["xd5"] = self.readVInt()

        super().decode(fields)


        return fields

    def execute(message, calling_instance, fields):
        print(fields)
        fields["Socket"] = calling_instance.client
        Messaging.sendMessage(20405, fields, calling_instance.player)
        Messaging.sendMessage(20559, fields, calling_instance.player)
        Messaging.sendMessage(24112, fields, calling_instance.player)

    def getMessageType(self):
        return 18977

    def getMessageVersion(self):
        return self.messageVersion