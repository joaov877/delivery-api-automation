#1    pedir uma letra
letra = input("Digite uma letra:")

if letra in 'aeiou':  # verificar se é vogal
  print("A letra digitada é uma vogal")
else:
  print("é uma consoante")



#2 pedir um preço de 3 produtos e informar qual é mais barato

  preco_produto_A = float(input("digite o preço do primeiro produto:"))
preco_produto_B = float(input("diite o preço do segundo produto"))
preco_produto_C = float(input("digite o preço do terçeiro produto"))

#2 Usando if, elif e else para encontrar o preço mais barato
if preco_produto_A < preco_produto_B and preco_produto_A < preco_produto_C:
    preco_mais_barato = preco_produto_A
elif preco_produto_B < preco_produto_A and preco_produto_B < preco_produto_C:
    preco_mais_barato = preco_produto_B
else:
    preco_mais_barato = preco_produto_C
#2 Exibindo o preço mais barato
print("O preço mais barato é: R$", preco_mais_barato)

#3
# faça um programa que leia 3 numeros e mostre em ordem decrescente
número_A= float(input("Digite um valor!:"))
número_B= float(input("Digite um valor!"))
número_C= float(input("Digite um valor!"))

if número_A < número_B and número_A < número_C:
   menor_valor = número_A
elif número_B < número_A and número_B < número_C:
   menor_valor = número_B
else:
  menor_valor = número_C

print("O preço mais barato é: R$",menor_valor)








def calculadora():
  while True:
    print("calculadora simples")
    print()
    print("1 soma")
    print("2 subtração")
    print("3 multiplicação")
    print("4 divisão")
    print("sair")

    operação = input("selecione uma opção ou "s" para sair")
    if operacao == "s" or operação =="s":
      print("obrigado por ultilizar a calcuadora simples")
      break

    if operacao  ['1','2','3','4']:
      print("operação invalida!, tente novamente.")
      continue
    numero_1= float(input("primeiro numero"))
    numero_2= float(input("segundo numero"))

    if operacao == "1":
      resultado == numero_1 + numero_2
      print("o resultado da operação soma é:", resultado)

    elif operacao == "2":
      resultado == numero_1 - numero_2
      print("o resultado da operação subtração é:", resultado)

    elif operacao == "3":
      resultado == numero_1 * numero_2
      print("o resultado da operação multiplicação é:", resultado)

    else:
     if numero_2 == 0:   
      print("o resultado desta operação não é possivel:")
      continue
     else:
      resultado == numero_1 / numero_2
      print("o resultado da operação é:", reultado)
      
calculadora()




