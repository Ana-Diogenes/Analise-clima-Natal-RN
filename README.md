# Temperatura em Natal (2020–2025)

## Objetivo
O projeto investiga como a temperatura de Natal - RN variou ao longo dos meses de 2020 a 2025.

## Dados
Os dados vieram de arquivos históricos anuais fornecidos pelo Instituto Nacional de Meteorologia (INMET), coletados da estação de Natal dos anos 2020 a 2025.

## Tratamento das falhas
Para evitar enviesar os dados, apenas meses que atendiam um mínimo de horas com registro foram considerados. O limite escolhido foi de 570 horas, cerca de 80% de um mês. Abaixo disso, os dados não seriam inteiramente confiáveis para análise.

## Resultados
![Temperatura média mensal](grafico.png)

O gráfico demonstra que, considerando os dados presentes, julho e agosto de 2023 ficaram acima dos mesmos meses nos outros anos, já as menores médias foram refistradas de maio a agosto de 2022. Além disso, os dados demonstram um padrão, em que o ano começa com maiores temperaturas, que caem em declínio durante o meio do ano, registrando as menores temperaturas, no geral, durante o mês 7. Após esse mês, as temperaturas voltam a subir até o final do ano, sem quedas significativas.

A maior média mensal de temperatura registrada foi em fevereiro de 2020 e a menor foi em julho de 2022.

## Limitações
Havia muitas informações ausentes, o que impossibilitou uma análise completa dos dados. Como é possível observar, o ano de 2021 inteiro não pode ser considerado para análise, pois havia poucos dados para serem usados de referência.

Além disso, a análise utilizou poucos anos (2020 - 2025), a fim de entender como a temperatura vem se apresentando nos últimos anos, o que não permite generalizações muito amplas para os próximos anos.

Outro ponto é que a divisão dos dias e meses segue o horário UTC, que é o padrão internacional, que está 3 horas à frente do horário local.

## Como rodar

Bibliotecas necessárias:
- pandas
- matplotlib

Instalar:

```bash
pip install pandas matplotlib
```

Executar:

```bash
python main.py
```

Os arquivos utilizados de referência estão na pasta `dados` e podem ser encontrados na íntegra em https://portal.inmet.gov.br/dadoshistoricos. Os comandos estão no arquivo `main.py`.