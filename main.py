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
horas_registradas = temperaturas.resample('MS').count()
media_horas_mes = temperaturas.resample('MS').mean()
meses_validos = media_horas_mes[horas_registradas>=570]

#grafico
for ano in range (2020,2026):
    temperaturas_do_ano = meses_validos[meses_validos.index.year == ano]
    plt.plot(temperaturas_do_ano.index.month, temperaturas_do_ano.values, marker = 'o', label = ano) #temperaturas...month = X // temperaturas...values = Y
plt.title('Temperatura média mensal em Natal (2020-2025)')
plt.xlabel('Mês')
plt.ylabel('Temperatura (°C)')
plt.xticks(range(1, 13)) #mostra os 12 meses
plt.legend()
plt.show()

