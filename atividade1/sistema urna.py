#verificaçao de idade
def verificar_idade(idade):
    if idade >=18:
        return True
        print('permitido votar')
    else:
        return False
        print('nao permitido voto')
idade = 18  
if verificar_idade(idade>=18):
    print('permitido')
else:
    print('nao permitido votar')

print('======   INICIO  ==============')
idade=int(input('informre sua idade: '))
resultado= verificar_idade(idade)
print(resultado)


nome = input('digite seu nome:')
endereço= input('digite endereço:')
n_titulo = int(input('digite numero titulo: '))

escolha=()
nome_candidato1= ['tiao']
nome_candidato2= ['juca']
nome_candidato3= ['mel']
print('==== ESCOLHA SEU CANDIDATO ========')

print('1', 'TIAO')

print('2', 'juca')

print('3','mel')


voto1=0
voto2=0
voto3=0
escolha = int(input('escolha opçao: '))
match escolha:
    case '1':
        print('  votar cadidato TIAO:')
        voto1 +=1
    case "2":
        print(' votar candidato JUCA:')
        voto2 +=1
    case '3':
        print('votar cadidato MEL:')
        voto3 +=1

    case _:
        print('escolha definida!!')

print('resultado')
print(f'tiao:{voto1}:voto')
print(f'juca:{voto2}:voto')
print(f'mel:{voto3}:voto')