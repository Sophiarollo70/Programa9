v = [2,6,8,3,9,8,1,21,4,14]
par = 0
impar = 0
cont = 0
tamanhovetor = len(v)

while cont < tamanhovetor:

    if((v[cont] % 2) == 0):
        par = par + 1
    else:
        impar = impar + 1
    cont = cont + 1

print("par:", par)
print("impar:", impar)