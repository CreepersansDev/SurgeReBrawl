import random

from Heart.Logic.LogicCommandManager import LogicCommandManager
from Heart.Packets.PiranhaMessage import PiranhaMessage

class EventLoad(PiranhaMessage):
    def encode(self):
        # Это тоже починить
        self.writeVInt(36) # event slot id
        for i in range(36):
            self.writeVInt(i+1)

        self.writeVInt(15) #Event Count    
        
        self.writeVInt(36)
        self.writeVInt(36)
        self.writeVInt(10)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        GODZILLAMaps = [737, 729, 730] 
        self.writeDataReference(15, random.choice(GODZILLAMaps)) # map id
        self.writeVInt(-1)
        self.writeVInt(1) # type
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1) #Modficator
        self.writeVInt(35)
        self.writeVInt(35)
        self.writeVInt(34)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        """
        self.writeString("/idk_collab_sb.sc")
        self.writeVInt(0)
        """
        
        self.writeBoolean(False) #String
        """
        self.writeString("/idk_collab_sb.sc")
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        self.writeBoolean(True) #врубить штука для эвента
        self.writeStringReference("a354a1b7f0242152ceab560a696c6e61c76c2874")
        self.writeStringReference("/690fcb08-841f-429c-b748-ee39b1063976_collab_godzilla.sc")
        self.writeBoolean(True) #крутой эвент врубится
        self.writeVInt(7)
        self.writeVInt(7)
        self.writeVInt(7)
        self.writeVInt(7)
        self.writeVInt(7)
        self.writeVInt(7)
        self.writeVInt(7)
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)

        self.writeVInt(3)
        self.writeVInt(30) 
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(100) 
        self.writeDataReference(15, 97) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1) #Modficator
        self.writeVInt(36)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        """
        self.writeString("/690fcb08-841f-429c-b748-ee39b1063976_collab_godzilla.sc")
        self.writeVInt(0)
        """
        
        self.writeBoolean(False) #String
        """
        self.writeString("/690fcb08-841f-429c-b748-ee39b1063976_collab_godzilla.sc")
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeStringReference("a354a1b7f0242152ceab560a696c6e61c76c2874")
        self.writeStringReference("/690fcb08-841f-429c-b748-ee39b1063976_collab_godzilla.sc")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)

        self.writeVInt(4)
        self.writeVInt(20) #Championship
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 454) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1) #Modficator
        self.writeVInt(36)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        """
        self.writeString("/idk_collab_sb.sc")
        self.writeVInt(0)
        """
        
        self.writeBoolean(False) #String
        """
        self.writeString("/idk_collab_sb.sc")
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)


        self.writeVInt(4)
        self.writeVInt(33) #BrawlBall
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 726) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1) #Modficator
        self.writeVInt(36)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        """
        self.writeString("/idk_collab_sb.sc")
        self.writeVInt(0)
        """
        
        self.writeBoolean(False) #String
        """
        self.writeString("/idk_collab_sb.sc")
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        
        self.writeVInt(4)
        self.writeVInt(2) #ShowDown
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 430) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        
        self.writeVInt(4)
        self.writeVInt(3) #Daily Event
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 10) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1) #Modficator
        self.writeVInt(36)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        
        self.writeVInt(4)
        self.writeVInt(4) #Team Event
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 441) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1) #Modficator
        self.writeVInt(36)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        
        self.writeVInt(4)
        self.writeVInt(5) #DUO SHOWDOWN
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 431) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        #Deafult Maps End
        
        #Candidate Day Maps Start
        self.writeVInt(4)
        self.writeVInt(12)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 10) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        #Candidate Day Maps End
        
        #Winner Day Map Start
        self.writeVInt(4)
        self.writeVInt(13)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 454) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # array
        
        self.writeBoolean(True) # MapMaker map structure array
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("t.me/Creepersans") # map name
        self.writeVInt(5) #game mode variation
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
       
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("by Creepersans")
        self.writeVInt(0)
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        #Winner Day Map End
        
        #Club League Start
        self.writeVInt(4)
        self.writeVInt(16)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, 10) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        
        self.writeVInt(4)
        self.writeVInt(17)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, -1) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        #Club League End
        
        #Piggy Clubs Start
        self.writeVInt(4)
        self.writeVInt(35)
        self.writeVInt(-1)
        self.writeVInt(72292)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, -1) # map id
        self.writeVInt(2)
        
        self.writeVInt(1)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        self.writeVInt(0)
        self.writeBoolean(False) # Power League array entr        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeVInt(-1)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeVInt(3)  #count maps 1
        self.writeDataReference(15, 726) #map 1
        self.writeDataReference(15, 726) #map 2
        self.writeDataReference(15, 726) #map 3
        self.writeVInt(3)  #count maps 2
        self.writeDataReference(15, 726) #map 1
        self.writeDataReference(15, 726) #map 2
        self.writeDataReference(15, 726) #map 3
        self.writeVInt(3) #modifier count
        self.writeVInt(23) #modifier 1
        self.writeVInt(21) #modifier 2
        self.writeVInt(20) #modifier 3
        self.writeVInt(2)
        self.writeBoolean(True) 
        self.writeVInt(2)
        self.writeVInt(7)
        
        self.writeVInt(3) #Count
        
        self.writeVInt(30) # starr drop rewards for 1 mesto
        self.writeVInt(23) # starr drop rewards for second mesto
        self.writeVInt(10) # starr drop rewards for 3 mesto
        #Piggy Clubs End
        
        #Hyper Event Start
        self.writeVInt(4)
        self.writeVInt(34)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, -1) # map id
        self.writeVInt(-1)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)        
        self.writeLong(0, 1) 
        self.writeDataReference(0, 0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(2)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        
        self.writeVInt(0)
        
        self.writeBoolean(False) #sub_6BA960
        """
        self.writeVInt(0)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(True) #String
        self.writeString("")
        self.writeVInt(0)
        self.writeBoolean(False) #String
        
        self.writeBoolean(False) #String
        
        
        self.writeVInt(-1)
        self.writeBoolean(True) #sub_689964
        self.writeString("")
        self.writeString("")
        self.writeBoolean(False) #sub_56EBF8
        """
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        """
        
        self.writeVInt(-1)
        
        
        
        self.writeVInt(1) 
        
        self.writeVInt(1)
        self.writeDataReference(0, 0)
        
        self.writeVInt(1) #
        self.writeVInt(0)
        
        self.writeVInt(0) 
        self.writeBoolean(False) #Piggy
        """
        self.writeVInt(0) #?
        self.writeVInt(0) #?
        self.writeVInt(1) #count
        self.writeVInt(0) #starr drops count
        """
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        #Hyper Event End

        #Range Battle Start
        self.writeVInt(4)
        self.writeVInt(14)
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(72292)
        self.writeVInt(10) 
        self.writeDataReference(15, -1) # map id
        self.writeVInt(3)
        self.writeVInt(2)
        self.writeString("")
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeVInt(1)
        self.writeVInt(-1)     
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False) # MapMaker map structure array
        self.writeVInt(0)
        self.writeBoolean(True) # Power League array entr
        self.writeVInt(24)
        self.writeString("BSCR-55 Brawl")
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeBoolean(True)
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeDataReference(0,0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(1)
        self.writeVInt(0)
        self.writeVInt(0)
        
        self.writeVInt(0)
        self.writeVInt(0)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeVInt(-1)
        self.writeBoolean(False)
        self.writeBoolean(False)
        self.writeVInt(3) # count maps 1
        self.writeDataReference(15, 726) #map 1
        self.writeDataReference(15, 726) #map 2
        self.writeDataReference(15, 726) #map 3
        self.writeVInt(3) # count maps 2
        self.writeDataReference(15, 726) #map1
        self.writeDataReference(15, 726) #map 2
        self.writeDataReference(15, 726) #map 3
        self.writeVInt(3) #modifier count
        self.writeVInt(23) #modifier 1
        self.writeVInt(21) #modifier 2
        self.writeVInt(20) #modifier 3
        self.writeVInt(5) #idk?
        
        self.writeBoolean(False) 
        self.writeBoolean(True) 
        self.writeVInt(1) 
        self.writeVInt(1) #Count?
        self.writeVInt(1)
        self.writeBoolean(False)
        self.writeVInt(1) #Count 1
        self.writeVInt(1) #Count 2
        self.writeBoolean(True)
        self.writeVInt(1)
        self.writeVInt(1)
        self.writeDataReference(0,0)
        self.writeVInt(1)
        self.writeVInt(1)
        #Range Battle End

    def decode(self):
        fields = {}
        return fields

    def execute(message, calling_instance, fields):
        pass

    def getMessageType(self):
        return 24101

    def getMessageVersion(self):
        return self.messageVersion
