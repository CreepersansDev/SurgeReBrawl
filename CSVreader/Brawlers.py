import csv

class Brawlers:
    def getBrawlerNameByID(id):
            with open('gameassets/csv_logic/characters.csv', encoding="utf-8") as csv_file:
                csv_reader = csv.reader(csv_file, delimiter=',')
                line_count = 0
                for row in csv_reader:
    
                    if line_count == 0 or line_count == 1:
                        line_count += 1
                    else:
                        if line_count - 2 == id:
                            print(line_count)
                            Brawlers = {"Brawlers": row[0]}
                            print(Brawlers)
                            break
                        if row[0] != "":
                            line_count += 1
            return Brawlers
    def getBrawlerIdByName(name):
        BrawlerID = -1

        with open('gameassets/csv_logic/characters.csv', encoding='utf-8') as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')

            line_count = 0

            for row in csv_reader:
                if line_count < 2:
                    line_count += 1
                    continue

                if not row[0]:
                    continue

            # Не считать выключенных
                if row[3] == "true":
                    continue

                if row[0] == name:
                    BrawlerID = line_count - 2
                    print(BrawlerID)
                    break

                line_count += 1

        return BrawlerID