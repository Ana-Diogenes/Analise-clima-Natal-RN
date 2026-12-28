import pandas as pd
import matplotlib.pyplot as plt

partes_climas = []
coluna = 'TEMPERATURA DO AR - BULBO SECO, HORARIA (°C)'

for ano in range (2020,2026):
    tabela = pd.read_csv (f'dados/natal-{ano}.csv', sep = ';', skiprows=8, decimal=',', encoding='latin-1')

    partes_climas.append(tabela)

total_climas = pd.concat(partes_climas)

total_climas['Data'] = pd.to_datetime(total_climas['Data'])
temperaturas = total_climas.set_index('Data')[coluna] 
temperatura_dia = temperaturas.resample('YS').count()
temperatura_dia.index = temperatura_dia.index.strftime('%Y') 
print(temperatura_dia)

# #grafico
# temperatura_dia.plot(marker='o')
# plt.title('Temperatura média mensal em Natal (2025)')
# plt.ylabel('°C')
# plt.xlabel('Mês')
# plt.grid()
# plt.show()

