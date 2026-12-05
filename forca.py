import random
palavras = [
    "abacate", "abismo", "aço", "ágora", "alegria",
    "algoritmo", "âncora", "aurora", "bússola", "cacau",
    "caderno", "camaleão", "carvalho", "cascata", "cetim",
    "ciclo", "cometa", "coruja", "cristal", "duna",
    "eclipse", "elefante", "enigma", "espelho", "estrela",
    "farol", "floresta", "fóssil", "galáxia", "granito",
    "horizonte", "ilha", "ímã", "inverno", "labirinto",
    "lanterna", "maré", "meteorito", "mosaico", "neblina",
    "oceano", "orquídea", "pêndulo", "prisma", "relâmpago",
    "semente", "solstício", "túnel", "vórtice", "zênite"
]

palavra_secreta = random.choice(palavras)
segredo = '_'*len(palavra_secreta)
chutes = 6
while chutes > 0:
    chute= input('Digite uma letra: ').lower() #transformar em lista vazia
    if len(chute) != 1:
        print('Digite apenas uma letra!')
    if chute in palavra_secreta:
        print('Você acertou!')
        for i in range(len(palavra_secreta)):
            if palavra_secreta[i] == chute:
                segredo = segredo[:i] + chute + segredo[i+1:]
                print(segredo)
    else:
        chutes = chutes-1
        print('RESTANTE: ',chutes)
        if chutes == 0:
            print('Você perdeu! A palavra era: ', palavra_secreta)
