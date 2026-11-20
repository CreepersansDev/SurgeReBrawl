import json
import random
import string


class Player:
    ClientVersion = "0.0.0"

    ID = [0, 1]
    Token = ""
    Name = "CSDE"
    Registered = True
    Thumbnail = 0
    Namecolor = 0
    Region = "RU"
    ContentCreator = "SurgeReBrawl"

    Coins = 99999
    PowerPoints = 999999
    Gems = 99999
    Blings = 9999
    FameCredits = 9999
    Trophies = 70000
    HighestTrophies = 70000
    TrophyRoadTier = 454
    Experience = 99999
    Level = 500
    Tokens = 200
    TokensDoubler = 1000
    battlepass = 26
    Title = -1
    BattlePin = -1
    BattleIcon1 = -1
    BattleIcon2 = -1
    ProfileBrawler = 0
    threevsthreewins = 0
    SelectedSkins = {0: {'skinID':0},1: {'skinID':0},2: {'skinID':0},3: {'skinID':0},4: {'skinID':0},5: {'skinID':0},6: {'skinID':0},7: {'skinID':0},8: {'skinID':0},9: {'skinID':0},10: {'skinID':0},11: {'skinID':0},12: {'skinID':0},13: {'skinID':0},14: {'skinID':0},15: {'skinID':0},16: {'skinID':0},17: {'skinID':0},18: {'skinID':0},19: {'skinID':0},20: {'skinID':0},21: {'skinID':0},22: {'skinID':0},23: {'skinID':0},24: {'skinID':0},25: {'skinID':0},26: {'skinID':0},27: {'skinID':0},28: {'skinID':0},29: {'skinID':0},30: {'skinID':0},31: {'skinID':0},32: {'skinID':0},34: {'skinID':0},35: {'skinID':0},36: {'skinID':0},37: {'skinID':0},38: {'skinID':0},39: {'skinID':0},40: {'skinID':0},41: {'skinID':0},42: {'skinID':0},43: {'skinID':0},44: {'skinID':0},45: {'skinID':0},46: {'skinID':0},47: {'skinID':0},48: {'skinID':0},49: {'skinID':0},50: {'skinID':0},51: {'skinID':0},52: {'skinID':0},53: {'skinID':0},54: {'skinID':0},56: {'skinID':0},57: {'skinID':0},58: {'skinID':0},59: {'skinID':0},60: {'skinID':0},61: {'skinID':0},62: {'skinID':0},63: {'skinID':0},64: {'skinID':0},65: {'skinID':0},66: {'skinID':0},67: {'skinID':0},68: {'skinID':0},69: {'skinID':0},70: {'skinID':0},71: {'skinID':0},72: {'skinID':0},73: {'skinID':0},74: {'skinID':0},75: {'skinID':0},76: {'skinID':0},77: {'skinID':0},78: {'skinID':0},79: {'skinID':0},80: {'skinID':0},81: {'skinID':0}}
    SelectedBrawlers = [0, 0, 0]
    PurchaseOffers = {}
    RandomizerSelectedSkins = []
    OwnedSprays = []
    OwnedPins = []
    OwnedThumbnails = []
    OwnedSkins = []
    IntValueEntry = {'DemoAccount': 0, 'WinStreak': 1000000, 'EsportButton': 1, 'SocialAge': 3}
    TrophiesGained = 0
    CoinsGained = 0
    GemsGained = 0
    BlingGained = 0
    TokensGained = -67676767
    delivery_items = {"skinID":0}
    OwnedBrawlers = {
        #0: {'CardID': 0, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 9999},
        1: {'CardID': 4, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        2: {'CardID': 8, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        3: {'CardID': 12, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        4: {'CardID': 16, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        5: {'CardID': 20, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        6: {'CardID': 24, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        7: {'CardID': 28, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        8: {'CardID': 32, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        9: {'CardID': 36, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        10: {'CardID': 40, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        11: {'CardID': 44, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        12: {'CardID': 48, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        13: {'CardID': 52, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        14: {'CardID': 56, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        15: {'CardID': 60, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        16: {'CardID': 64, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        17: {'CardID': 68, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        18: {'CardID': 72, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        19: {'CardID': 95, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        20: {'CardID': 100, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        21: {'CardID': 105, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        22: {'CardID': 110, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        23: {'CardID': 115, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        24: {'CardID': 120, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        25: {'CardID': 125, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        26: {'CardID': 130, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        27: {'CardID': 177, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        28: {'CardID': 182, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        29: {'CardID': 188, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        30: {'CardID': 194, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        31: {'CardID': 200, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        32: {'CardID': 206, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        34: {'CardID': 218, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        35: {'CardID': 224, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        36: {'CardID': 230, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        37: {'CardID': 236, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        38: {'CardID': 279, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        39: {'CardID': 296, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        40: {'CardID': 303, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        41: {'CardID': 320, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        42: {'CardID': 327, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        43: {'CardID': 334, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        44: {'CardID': 341, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        45: {'CardID': 358, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        46: {'CardID': 365, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        47: {'CardID': 372, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        48: {'CardID': 379, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        49: {'CardID': 386, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        50: {'CardID': 393, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        51: {'CardID': 410, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        52: {'CardID': 417, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        53: {'CardID': 427, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        54: {'CardID': 434, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        56: {'CardID': 448, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        57: {'CardID': 466, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        58: {'CardID': 474, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        59: {'CardID': 491, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        60: {'CardID': 499, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        61: {'CardID': 507, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        62: {'CardID': 515, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        63: {'CardID': 523, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        64: {'CardID': 531, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        65: {'CardID': 539, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        66: {'CardID': 547, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        67: {'CardID': 557, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        68: {'CardID': 565, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        69: {'CardID': 573, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        70: {'CardID': 581, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        71: {'CardID': 589, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        72: {'CardID': 597, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        73: {'CardID': 605, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        74: {'CardID': 619, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        75: {'CardID': 633, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        76: {'CardID': 642, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        77: {'CardID': 655, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        78: {'CardID': 663, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        79: {'CardID': 671, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        80: {'CardID': 730, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
        81: {'CardID': 748, 'Trophies': 1250, 'HighestTrophies': 1250, 'PowerLevel': 11},
    }

    def __init__(self):
        pass

    def getDataTemplate(self, highid, lowid, token):
        if highid == 0 or lowid == 0:
            self.ID[0] = int(''.join([str(random.randint(0, 9)) for _ in range(1)]))
            self.ID[1] = int(''.join([str(random.randint(0, 9)) for _ in range(8)]))
            self.Token = ''.join(random.choice(string.ascii_letters + string.digits) for i in range(40))
        else:
            self.ID[0] = highid
            self.ID[1] = lowid
            self.Token = token

        DBData = {
            'ID': self.ID,
            'Token': self.Token,
            'Name': self.Name,
            'Registered': self.Registered,
            'Thumbnail': self.Thumbnail,
            'Namecolor': self.Namecolor,
            'Region': self.Region,
            'ContentCreator': self.ContentCreator,
            'Coins': self.Coins,
            'PowerPoints' : self.PowerPoints,
            'Gems': self.Gems,
            'Blings': self.Blings,
            'Trophies': self.Trophies,
            'HighestTrophies': self.HighestTrophies,
            'TrophyRoadTier': self.TrophyRoadTier,
            'Experience': self.Experience,
            'Level': self.Level,
            'Tokens': self.Tokens,
            'TokensDoubler': self.TokensDoubler,
            'SelectedBrawlers': self.SelectedBrawlers,
            'OwnedPins': self.OwnedPins,
            'OwnedSprays': self.OwnedSprays,
            'OwnedThumbnails': self.OwnedThumbnails,
            'OwnedBrawlers': self.OwnedBrawlers,
            'OwnedSkins': self.OwnedSkins,
            'SelectedSkins' : self.SelectedSkins,
            'PurchaseOffers' : self.PurchaseOffers,
            'delivery_items': self.delivery_items
        }
        return DBData

    def toJSON(self):
        return json.loads(json.dumps(self, default=lambda o: o.__dict__,
            sort_keys=True, indent=4))