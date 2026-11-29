import csv

class Brawlers:
    def getBrawlerNameByID(id): 
        with open('gameassets/csv_logic/characters.csv', encoding="utf-8") as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            line_count = 0
            for row in csv_reader:
                if line_count == 0 or line_count == 1:
                    line_count += 1
                    continue

                if not row or not row[0]: # Пропускаем пустые строки (подуровни/навыки)
                    continue

                # Проверяем совпадение ID ДО проверки на выключенного бойца,
                # иначе нумерация следующих бойцов собьется
                if line_count - 2 == id:
                    if row[2].lower() == "true":
                        line_count += 1
                        continue
                        
                    print(line_count)
                    result = {"Brawlers": row[0]}
                    print(result)
                    break # Выходим в любом случае, так как нужный ID уже проверен

                line_count += 1
            
            return result

    def getBrawlerId(id):
                with open('gameassets/csv_logic/characters.csv', encoding="utf-8") as csv_file:
                    csv_reader = csv.reader(csv_file, delimiter=',')
                    line_count = 0
                    for row in csv_reader:
        
                        if line_count < 2:
                            line_count += 1
                            continue
                        
                        if not row[0]:
                            continue
                        
                                    # Не считать выключенных
                        if row[2] == "true":
                            continue
                        
                        if line_count == id:
                            break
                            
                        line_count += 1
                return line_count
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

    def getBrawlerInfoByName(name):
            with open('gameassets/csv_logic/cards.csv', encoding="utf-8") as csv_file:
                csv_reader = csv.reader(csv_file, delimiter=',')
                line_count = 0
                for row in csv_reader:
    
                    if line_count == 0 or line_count == 1:
                        line_count += 1
                    else:
                        if row[3] == name and row[8] == "0":
                            print(line_count)
                            CardAll = row
                            #if CardAll['Blings'] == 0 and CardAll['Gems'] == 0 and CardAll['Coins'] == 0:
                                #pass
                            print(row)
                            break
                        if row[0] != "":
                            line_count += 1

            return CardAll,line_count