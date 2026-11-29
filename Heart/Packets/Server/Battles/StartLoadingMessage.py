from Heart.Logic.LogicLong import LogicLong
from Heart.Packets.PiranhaMessage import PiranhaMessage


class StartLoadingMessage(PiranhaMessage):
    
    result = (
    b"..............B.."
    b"................."
    b"................."
    b"B................"
    b"......44444.....B"
    b"................."
    b".....44...44....."
    b"MMMMMMMMMMMMMMMMM"
    b"RD......D.....D.R"
    b"R...............R"
    b"R...............R"
    b"R...............R"
    b"R.........0.....R"
    b"R....0..........R"
    b"R.......0.......R"
    b"R..........0....R"
    b"R......0........R"
    b"R...............R"
    b"MMMMMMM...MMMMMMM"
    b"MMMMMM.....MMMMMX"
    b"T..RRM.0...MRRRRR"
    b".D.RRM.....MRRD.."
    b"...RRM..YYYMRR..D"
    b"D...RM.....M....."
    b"...DRM.0...M....T"
    b".....M.....M.D..."
    b".....M.....M....."
    b".....MYYY..M...RR"
    b".....M.....M...RR"
    b".....M...0.M...RR"
    b"RR...M.....M....."
    b"RR...M.....M....."
    b".....MC.1.CM....."
    )


    
    
    def __init__(self, messageData):
        super().__init__(messageData)
        self.messageVersion = 0

    def encode(self, fields, player):
        self.writeInt(1)
        self.writeInt(0)
        self.writeInt(0)

        self.writeInt(1)# 1
        for i in range(1):
            print(*player.ID)
            self.writeLong(*player.ID) #High,Low ID
            self.writeVInt(i) #index
            self.writeVInt(0) #team index 1
            self.writeVInt(0) #xd
            self.writeInt(0)#xd
            self.writeVInt(1)

            self.writeDataReference(16,0)
            self.writeBoolean(False)
            self.writeBoolean(False)
            self.writeBoolean(False)
            self.writeDataReference(29,0)
            self.writeDataReference(0,0)
            self.writeVInt(0)

            self.writeString(player.Name)
            self.writeVInt(100)
            self.writeVInt(28000000)
            self.writeVInt(43000000)
            self.writeVInt(43000000)

            self.writeBoolean(False)
            self.writeBoolean(False)
            self.writeDataReference(0,0)
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeVInt(0)
            self.writeDataReference(0,0)
            self.writeDataReference(0,0)
            self.writeDataReference(0,0)
            self.writeDataReference(0,0)
            self.writeVInt(0)
            


        self.writeInt(0)# 2

        self.writeInt(0)# 3

        self.writeInt(0)

        self.writeVInt(0) #GameMode
        self.writeVInt(1) #MapMode
        self.writeVInt(0) #gamemode
        self.writeVInt(0)
        self.writeBoolean(False)
        self.writeVInt(0) #SpectateMode
        self.writeVInt(0)
        self.writeDataReference(15,0)
        self.writeBoolean(True)
        self.writeVInt(19)
        self.writeVInt(0)
        self.writeString("Tutorial")
        self.writeVInt(0) #Gamemode
        self.writeDataReference(54, 0)
        self.writeBytes(self.result, len(self.result))
        #TODO
        self.writeVInt(player.ID[0])
        self.writeVInt(player.ID[1])
        self.writeString(player.Name)
        self.writeVInt(1)#state 
        self.writeVInt(-1)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # show quit
        


    def decode(self):
        return {}

    def execute(message, calling_instance, fields):
        pass

    def getMessageType(self):
        return 20559

    def getMessageVersion(self):
        return self.messageVersion