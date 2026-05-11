temperaturas = [[28, 31, 34, 33],
                [25, 27, 29, 28],
                [32, 35, 36, 34],
                [24, 26, 25, 27]]

sala = 0
for i in range(len(temperaturas)):
    sala += 1
    print (f'Sala {sala}')
    media = sum(temperaturas[i]) / len(temperaturas)
    print(f'Media = {media}')
    cont = 0
    
    for j in range(len(temperaturas[i])):
            if (temperaturas[i][j] >= 33):
                cont += 1

    print(f'Registros criticos: {cont}')