import pandas as pd

filmes = {
    'título': ['Titanic', 'Os Bons Companheiros', 'Ta dando onda'],
    'ano': [1998, 1990, 2007],
    'gênero': ['Romance', 'Máfia', 'Animação']
}

print('\nFILMES')
print(50*'-')
df_filmes = pd.DataFrame(filmes)
print(df_filmes)
print('\nTítulos')
print(50*'-')
print(df_filmes['título'])
