#vogal_proxima = ['a', 'a', 'a', 'e', 'e', 'e', 'e', 'i', 'i', 'i', 'i', 'i', 'o', 'o', 'o', 'o', 'o', 'o', 'u', 'u', 'u', 'u', 'u', 'u', 'u', 'u']
# a a a e e e e i i i i i o o o o o o u u u u u u
# a b c d e f g h i j k l m n o p q r s t u v x z
#proxima_consoante = [None, 'c', 'd', 'f', None, 'g', 'h', 'j', None, 'k', 'l', 'm', 'n', 'p', None, 'q', 'r', 's', 't', 'v', None, 'w', 'x', 'y', 'z', 'z']
# None c d f None g h j None k l m n p None q r s t v None x z z
#  a   b c d  e   f g h  i   j k l m n  o   p q r s t  u   v x z
#vogais = ['a', 'e', 'i', 'o', 'u']
texto = list(input())
cifrado = ""

alfabeto = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'x', 'z']
letra_cifrada = ["a", "bac", "cad", "def", "e", "feg", "geh", "hij", "i", "jik", "kil", "lim", "mon", "nop", "o", "poq", "qor", "ros", "sut", "tuv", "u", "vux", "xuz", "zuz"]

#for letra in texto:
#    if letra not in vogais:
#        cifrado += letra # consoante original
#        pos = ord(letra) - 97
#        cifrado += vogal_proxima[pos] # vogal mais proxima
#       cifrado += proxima_consoante[pos] # proxima consoante
#    else:
#        cifrado += letra

for letra in texto:
    pos = alfabeto.index(letra)
    cifrado += letra_cifrada[pos]

print(cifrado)