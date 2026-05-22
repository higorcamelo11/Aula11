import pandas as pd


dados = {
    'cargos': ['assistente', 'auxiliar', 'gerente'],
    'salários': [2500, 1800, 7500]
}


print('\nDICIONÁRIOS: Informações dos Funcionários: ')
print(30*'-')
print(dados)
print(dados['cargos'])
print(dados['salários'])
print(dados['salários'][0])

# Pandas:

print('\nDATAFRAME (PANDAS): ')
print(30*'-')
df_dados = pd.DataFrame(dados)
print(df_dados)
print(df_dados['cargos'])  # Séries
print(df_dados['salários'].sum())  # Séries
print(df_dados['salários'].max())  # MAIOR
print(df_dados['salários'].min())  # MENOR
print(df_dados['salários'].mean())  # MÉDIA

