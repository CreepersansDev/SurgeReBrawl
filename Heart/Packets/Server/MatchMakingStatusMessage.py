from Heart.Packets.PiranhaMessage import PiranhaMessage


class MatchMakingStatusMessage(PiranhaMessage):
    def __init__(self, messageData):
        super().__init__(messageData)
        self.messageVersion = 0

    def encode(self, fields, player):
        self.writeInt(15) # время
        self.writeInt(0) # зашло 
        self.writeInt(0) #надо
        self.writeInt(0)  #хз
        self.writeInt(0) #хз
        self.writeBoolean(True) #врубить время

    def decode(self):
        return {}

    def execute(message, calling_instance, fields):
        pass

    def getMessageType(self):
        return 20405

    def getMessageVersion(self):
        return self.messageVersion