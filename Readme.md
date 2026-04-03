Este projeto responde a uma pergunta comum: vale mais a pena pagar à vista ou parcelar "sem juros"?

Trata-se de uma simplificação pelos seguintes motivos: 

- Não considera limitações no orçamento ao longo do tempo, assumindo que a renda do indivíduo é suficiente para arcar com as parcelas sem comprometer seu consumo.

- Supõe que o valor a ser parcelado não tenha juros e esteja dentro do limite de crédito disponibilizado;

- Assume que a pessoa toma decisões racionais, sem ser influenciada por fatores como sensação de “dinheiro sobrando” e preferência por consumir no presente;

- Por usar dados *ex-post*, não leva em conta o risco dos investimentos, tratando os retornos como se fossem certos;


Utilizando dados *ex-post*, conceitos de custo de oportunidade e deterioração do poder de compra do dinheiro, o algoritmo simula o autofinanciamento das parcelas — ou seja, o valor não utilizado no pagamento à vista é mantido aplicado ao longo do período das parcelas — e compara o custo de oportunidade do pagamento à vista considerando diferentes taxas de retorno:

1) CDI
2) Ibovespa
3) Taxa personalizada

Os resultados são apresentados em termos nominais e reais (ajustados pela inflação). A incorporação da inflação permite capturar alteração do valor do dinheiro ao longo do tempo, relevante ao analisar o impacto financeiro da decisão dependendo do cenário inflacionário do período.


## Exemplo concreto utilizando a inflação

- **Preço à vista:** R$ 3.000  
- **Parcelamento:** 12x de R$ 250 (sem juros)  
- **Inflação (IPCA):** 1% ao mês  

$$
VP = \sum_{t=1}^{12} \frac{250}{(1 + 0{,}01)^t}
$$

$$
VP = 250 \cdot \frac{1 - (1 + 0{,}01)^{-12}}{0{,}01}
$$

$$
(1 + 0{,}01)^{12} \approx 1{,}1268
$$

$$
(1 + 0{,}01)^{-12} \approx 0{,}887
$$

$$
VP \approx 250 \cdot \frac{1 - 0{,}887}{0{,}01}
$$

$$
VP \approx 250 \cdot 11{,}3
$$

$$
VP \approx 2825
$$

- **Ganho líquido:**

$$
\text{Ganho} = 3000 - 2825
$$

$$
\text{Ganho} = 175
$$

Considerendo apenas a inflação, parcelar equivale a um desconto implícito de aproximadamente 5,8% em relação ao pagamento à vista.