import random

boi = ['♠', '♥', '♦', '♣']
karti = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']

teste = []
for b in boi:
    for k in karti:
        teste.append((k,b))

random.shuffle(teste)

p1 = teste[:26]
p2 = teste[26:]

def stoinost(k):
    if k[0] == 'J':
        return 11
    elif k[0] == 'Q':
        return 12
    elif k[0] == 'K':
        return 13
    elif k[0] == 'A':
        return 14
    else:
        return int(k[0])

rund = 1
while len(p1) > 0 and len(p2) > 0:
    input(f"\nНатисни Enter за рунд {rund}")
    rund += 1

    k1 = p1.pop(0)
    k2 = p2.pop(0)
    print("Играч 1:", k1[0]+k1[1], "vs", "Играч 2:", k2[0]+k2[1])

    s1 = stoinost(k1)
    s2 = stoinost(k2)

    if s1 > s2:
        print("Играч 1 печели рунда!")
        p1.append(k1)
        p1.append(k2)
    elif s2 > s1:
        print("Играч 2 печели рунда!")
        p2.append(k1)
        p2.append(k2)
    else:
        print("Война!")
        voina= [k1, k2] 

        if len(p1) > 0 and len(p2) > 0:
            k1_voina = p1.pop(0)
            k2_voina = p2.pop(0)
            voina += [k1_voina, k2_voina]

            print(f"Играч 1 тегли {k1_voina}, Играч 2 тегли {k2_voina}")

            if stoinost(k1_voina) > stoinost(k2_voina):
                print("Играч 1 печели войната!\n")
                p1 += voina
            elif stoinost(k1_voina) < stoinost(k2_voina):
                print("Играч 2 печели войната!\n")
                p2 += voina
            else:
                print("Oтново война! Тези карти се губят.\n")
        else:
            print("Няма достатъчно карти за война.\n")
            break



    print("Карти:", len(p1), "-", len(p2))
    if rund % 10 == 0:
        print("Разбъркваме тестетата, за да не се въртят едни и същи карти!\n")
        random.shuffle(p1)
        random.shuffle(p2)

if len(p1) > len(p2):
    print("\nИграч 1 печели играта!")
else:
    print("\nИграч 2 печели играта!")
