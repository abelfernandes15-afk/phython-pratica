
#entrada de dados
jogadores  = {}
pontuação_inicial = {}

for i  in  range ( 5 ):
 nome  =  input ( 'digite nome do jogador:' )
 pontuação  =  input ( 'digite pontos:' )
 print ( f' { nome } : { pontuação } ' )

jogadores [ nome ] =  pontuação
for  jogadores [ nome ], pontuação_inicial  in  jogadores .items ():
  print ( f' { jogadores [ nome ] } | { pontuação } ' )

#jogador existente
busca=input('digite a busca')

if  jogadores :
   print ( 'jogador encontrado na lista' )

else :
     print ( 'jogador não encontrado na lista' )

#tabela atualizada
for nomes,pontuaçao in jogadores.items():
   print(f'{nome} | {pontuaçao}')