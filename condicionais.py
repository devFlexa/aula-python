# Condicionais - if elif else
''' 
E ae Thiago, bora dar uma saida hoje? 
Se eu terminar meu trabalho aqui eu consigo.
'''
trabalho_terminado = False
if trabalho_terminado == True:
    print('Bora!')
else:
    print('não posso sair')

'''syntaxe
if condicao:
    # código se verdadeiro
else:
    # código em qualquer outro caso
'''


'''
Ei, Você consegue me ajudar a mover essas caixas lá para
fora hoje a tarde? 

Se eu estiver livre, sim. Mas se não der, pede meu
irmão para te ajudar
'''
estou_livre = input('Você está livre s/n ')
if estou_livre == 's':
    print('ok, bora mover as caixas!')
else:
    print('Pede ajuda pro meu irmão')

# Como lidar com mais que 2 condições?
'''
Eu cheguei atrasado na aula. Ainda posso entrar?

Se for a primeira ou segunda vez que você chega atrasado, pode sim.
Mas se for a terceira vez, você será suspenso.
'''
atrasos = int(input('Quantas faltas você tem? '))
if atrasos >= 3:
    print('você está suspenso!')
elif atrasos == 2:
    print('mais uma falta e estará suspenso!')
elif atrasos == 1:
    print('mais duas faltas e estará suspenso')
else:
    print('pode entrar')


# Problema:
# Crie um programa que recebe dois valores e exibe qual é o maior entre eles.
'''
# Método 5Q's para montar um algorítimo:

Analise criticamente o problema e descubra:
(Tente explicar este problema para você mesmo em voz alta e peça mais
 informações/investigue mais até você compreenda completamente o problema.)

1. Quais são os dados de entrada necessários?
- o primeiro valor
- o segundo valor

2. O que devo fazer com estes dados?
- Comparar qual é o maior entre eles

3. Quais são as restrições deste problema?
- Preciso ter um primeiro valor
- Preciso ter um segundo valor

4. Qual é o resultado esperado?
- Exibir o maior valor na tela

5. Qual é a sequência de passos a ser feita para chegar ao resultado esperado?
(pseudocódigo)

receber primeiro valor
receber segundo valor
comparar se o primeiro valor é maior que o segundo valor
se for, exibir: "primeiro valor é maior"
caso contrário, exibir segundo valor é maior
'''
primeiro_valor = int(input('Digite o 1° valor: '))
segundo_valor = int(input('Digite o 2° valor: '))

if primeiro_valor > segundo_valor:
    print('O 1° valor é maior')
else:
    print('O 2° valor é maior')