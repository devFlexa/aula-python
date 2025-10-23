# Variáveis
velocidade_internet = 400
print(velocidade_internet)
# Números inteiros(int)
idade = 15
# Números decimais(float)
nota = 8.5
# Textos(string)(str)
nome_completo = 'Thiago Flexa'
# Booleanos(True ou False)(bool)
pode_entrar = True

print(type(pode_entrar))

# Problema 1 - Valor por hora
# Escreva um programa que retorna o valor hora de um funcionário
# com base no seu salário mensal e horas trabalhadas por mês.
'''

# Método 5Q's para montar um algorítimo:

Analise criticamente o problema e descubra:
(Tente explicar este problema para você mesmo em voz alta e peça mais
 informações/investigue mais até você compreenda completamente o problema.)

1. Quais são os dados de entrada necessários?
- Salário Mensal
- Quantidade de horas trabalhadas

2. O que devo fazer com estes dados?
- Calcular o valor hora

3. Quais são as restrições deste problema?
- Precisa ter um valor do salário mensal
- Precisa ter um valor da quantidade de horas trabalhadas

4. Qual é o resultado esperado?
- Exibir o valor hora da pessoa, com base no cálculo de valor hora

5. Qual é a sequência de passos a ser feita para chegar ao resultado esperado?
(pseudocódigo)

receber salário mensal
receber quantidade de horas trabalhadas
valor hora = salário mensal / quantidade de horas trabalhadas
exibir valor hora

'''
salario_mensal = input('Qual é o seu salário mensal: ')
horas_trabalhadas = input('Quantas horas trabalha por mês: ')
valor_hora = float(salario_mensal) / int(horas_trabalhadas)
print(valor_hora)