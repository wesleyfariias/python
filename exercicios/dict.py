filmes = ['star wars', 'matrix', 'mr. robot', 'o preço do amanhã', 'a vida é bela']
datas = ('01/02/2023', '12/10/2020', '05/06/2019', '22/08/2021', '10/11/2018')

filmes_dict = {}

for i in range(len(filmes)):
    filmes_dict[filmes[i]] = datas[i]


print(filmes_dict)