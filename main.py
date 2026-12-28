import pandas as pd
import matplotlib.pyplot as plt

tabela = pd.read_csv ('clima-natal.csv', sep = ';', skiprows=8, decimal=',', encoding='latin-1')

coluna = 'TEMPERATURA DO AR - BULBO SECO, HORARIA (°C)'

'''print (tabela[coluna].head())
print(tabela.columns)
tabela.info()'''

'''valores faltando
print (tabela[coluna].isna().sum())'''

#Media de temperatura por dia ('D' = Day)(mean = media)
tabela['Data'] = pd.to_datetime(tabela['Data'])
temperaturas = tabela.set_index('Data')[coluna] #liga temperatura a data
temperatura_dia = temperaturas.resample('D').mean()
#print(temperatura_dia)

#grafico
temperatura_dia.plot()
plt.title('Temperatura media por dia')
plt.ylabel('°C')
plt.show()