# Tech Challenge — Case E-commerce Olist

![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Data Analytics](https://img.shields.io/badge/Data%20Analytics-Regional%20Growth-EC0A46?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)

## Sobre o projeto

Este projeto foi desenvolvido como parte do Tech Challenge da Pós-Tech em Data Analytics da FIAP.

A análise utiliza a base pública de e-commerce da Olist para investigar o desempenho comercial da operação entre setembro de 2016 e outubro de 2018, com foco em receita, crescimento regional, categorias de produtos e satisfação dos clientes.

O objetivo é transformar dados históricos de vendas em recomendações executivas para apoiar a priorização de estados e categorias com maior potencial de expansão.

## Pergunta norteadora

> Quais estados e categorias de produto concentram o maior potencial de crescimento de receita na Olist, e quais alavancas comerciais podem ser priorizadas para acelerar essa expansão?

## Objetivo

Avaliar o desempenho da Olist sob as perspectivas de:

- Receita e evolução temporal.
- Volume de pedidos.
- Ticket médio.
- Distribuição regional.
- Crescimento da receita por estado.
- Participação das categorias.
- Composição do mix por UF.
- Quantidade de sellers.
- Satisfação dos clientes.
- Oportunidades de expansão comercial.

## Contexto do negócio

A Olist atua como uma plataforma de e-commerce que conecta vendedores a consumidores por meio de um marketplace.

Nesse modelo, o crescimento não depende apenas do aumento do número de pedidos. Também é necessário compreender:

- Onde a receita está concentrada.
- Quais regiões apresentam maior crescimento.
- Quais categorias sustentam o faturamento.
- Onde existe espaço para expansão.
- Se a operação consegue sustentar o crescimento com boa experiência para o cliente.

A análise foi construída para responder essas questões sob uma perspectiva regional e categórica.

## Dados utilizados

O projeto utiliza o Brazilian E-Commerce Public Dataset by Olist, disponibilizado publicamente para análises de e-commerce.

As principais tabelas utilizadas foram:

- `olist_orders_dataset`
- `olist_order_items_dataset`
- `olist_order_payments_dataset`
- `olist_order_reviews_dataset`
- `olist_customers_dataset`
- `olist_sellers_dataset`
- `olist_products_dataset`
- `product_category_name_translation`

## Modelo de dados

Foi construído um modelo dimensional em formato de esquema estrela, integrando tabelas fato e dimensões relacionadas ao processo de vendas.

### Tabelas fato

- Pedidos.
- Itens dos pedidos.
- Pagamentos.
- Avaliações dos clientes.

### Dimensões

- Clientes.
- Produtos.
- Sellers.
- Datas.
- Categorias de produtos.
- Tipos de pagamento.
- Status dos pedidos.

Esse modelo permite cruzar receita, pedidos, clientes, categorias, estados e avaliações em uma única camada analítica.

## Principais métricas

As principais medidas utilizadas no dashboard foram:

- Receita total.
- Quantidade de pedidos.
- Ticket médio.
- Receita por UF.
- Receita por categoria.
- Crescimento YoY.
- Participação da receita por UF.
- Participação da categoria dentro da UF.
- Quantidade de sellers por UF.
- Nota média por UF.
- Distribuição das avaliações.

## Indicadores gerais

A operação analisada apresenta aproximadamente:

| Indicador         |     Resultado |
| ----------------- | ------------: |
| Pedidos           |        99 mil |
| Receita total     | R$ 16 milhões |
| Ticket médio      |     R$ 160,58 |
| Reviews           |        99 mil |
| Nota média        |          4,09 |
| Reviews positivos |           77% |
| Reviews negativos |           15% |

Os indicadores demonstram que a operação possui escala relevante, mas apresenta concentração regional e categórica.

## Análises desenvolvidas

### 1. Visão geral

A visão geral consolida os principais indicadores da operação:

- Receita total.
- Quantidade de pedidos.
- Ticket médio.
- Total de reviews.
- Nota média.
- Percentual de avaliações positivas e negativas.

Essa página apresenta o contexto geral antes do aprofundamento regional.

### 2. Evolução da receita

A análise temporal compara:

- Receita mensal.
- Quantidade de pedidos por período.
- Ticket médio.

Essa visão permite identificar se o crescimento da operação foi orientado principalmente por aumento de volume ou por aumento do valor médio dos pedidos.

### 3. Receita por estado

A análise regional mostra forte concentração em alguns estados.

Os principais destaques são:

| UF  | Receita aproximada | Pedidos | Crescimento YoY |
| --- | -----------------: | ------: | --------------: |
| SP  |    R$ 5,92 milhões |  41.375 |          34,93% |
| RJ  |    R$ 2,13 milhões |  12.762 |           2,21% |
| MG  |     R$ 1,86 milhão |  11.544 |          19,61% |
| PR  |       R$ 800,9 mil |   4.998 |          31,30% |
| SC  |       R$ 610,2 mil |   3.612 |          23,54% |
| PB  |         R$ 141 mil |     532 |          24,13% |

São Paulo se destaca por combinar escala, volume de pedidos e crescimento relevante.

Rio de Janeiro possui receita elevada, mas crescimento mais moderado, caracterizando um mercado mais maduro.

Paraná e Santa Catarina apresentam oportunidades de expansão por combinarem crescimento positivo com base comercial relevante.

### 4. Escala versus crescimento

Foi desenvolvido um gráfico de dispersão relacionando:

- Receita total.
- Crescimento YoY.
- Quantidade de pedidos.

Essa análise permite separar os estados em diferentes perfis:

| Perfil              | Características                                |
| ------------------- | ---------------------------------------------- |
| Expansão imediata   | Receita relevante e crescimento acima da média |
| Expansão sustentada | Receita relevante e crescimento positivo       |
| Mercado consolidado | Receita elevada e crescimento baixo            |
| Mercado emergente   | Receita baixa e crescimento alto               |
| Monitoramento       | Receita e crescimento baixos                   |

Um percentual de crescimento elevado não representa necessariamente maior oportunidade. Estados com poucos pedidos podem apresentar grandes variações percentuais sem gerar impacto financeiro relevante.

### 5. Categorias prioritárias

As categorias com maior participação na receita são:

| Categoria                | Participação |
| ------------------------ | -----------: |
| Casa e mobiliário        |       22,16% |
| Tecnologia               |       17,32% |
| Outros                   |       17,00% |
| Beleza e cuidado pessoal |       11,97% |
| Moda e acessórios        |       10,86% |

Casa e mobiliário e tecnologia aparecem como as principais categorias para sustentar estratégias de expansão.

### 6. Análise UF × categoria

A análise cruzada entre estados e macro categorias mostra que o mix de produtos varia entre as regiões.

Foram selecionadas seis UFs para o recorte executivo:

- São Paulo.
- Rio de Janeiro.
- Minas Gerais.
- Paraná.
- Santa Catarina.
- Paraíba.

A seleção foi feita para representar diferentes perfis de mercado:

- Estados com alta escala.
- Estados com crescimento consistente.
- Mercado consolidado.
- Mercado emergente.

#### Interpretação por estado

**São Paulo**

Principal mercado da operação, com maior receita e volume de pedidos. A recomendação é ampliar categorias líderes, sortimento, retenção e venda cruzada.

**Rio de Janeiro**

Mercado relevante em receita, mas com crescimento mais moderado. O foco deve ser eficiência comercial, aumento de ticket, recompra e melhoria da experiência.

**Minas Gerais**

Mercado relevante, com crescimento positivo e mix diversificado. Apresenta oportunidade de expansão sustentada.

**Paraná**

Estado com crescimento expressivo e base comercial relevante. Pode receber campanhas regionais e ampliação das categorias de melhor desempenho.

**Santa Catarina**

Apresenta crescimento consistente e potencial para expansão direcionada de categorias líderes.

**Paraíba**

Mercado menor, mas com crescimento positivo. Deve ser trabalhado por meio de campanhas-piloto e validação progressiva antes da ampliação dos investimentos.

### 7. Logística e satisfação

A análise de logística e satisfação complementa a visão comercial ao avaliar a capacidade de sustentar crescimento com qualidade.

Entre as UFs selecionadas, as notas médias observadas foram:

| UF  | Nota média |
| --- | ---------: |
| PR  |      4,180 |
| SP  |      4,174 |
| MG  |      4,136 |
| SC  |      4,072 |
| PB  |      4,019 |
| RJ  |      3,875 |

Paraná e São Paulo apresentam as maiores notas médias do recorte.

O Rio de Janeiro apresenta a menor nota média entre as UFs selecionadas, apesar de sua relevância em receita. Esse resultado reforça a necessidade de priorizar melhoria da experiência e retenção antes de realizar uma expansão mais agressiva.

A quantidade de sellers também é concentrada em São Paulo, que possui aproximadamente 1.849 sellers, muito acima das demais UFs.

## Critério de priorização

A priorização dos estados foi baseada na combinação de:

- Receita total.
- Crescimento da receita.
- Volume de pedidos.
- Mix de categorias.
- Nota média.
- Capacidade de oferta representada pela quantidade de sellers.

### Classificação final

| UF  | Perfil              | Estratégia                       |
| --- | ------------------- | -------------------------------- |
| SP  | Expansão imediata   | Escalar mantendo a qualidade     |
| PR  | Expansão imediata   | Acelerar campanhas e sortimento  |
| SC  | Expansão imediata   | Expandir categorias líderes      |
| MG  | Expansão sustentada | Capturar crescimento incremental |
| RJ  | Mercado consolidado | Melhorar eficiência e retenção   |
| PB  | Mercado emergente   | Testar antes de escalar          |

## Recomendações executivas

### São Paulo

- Ampliar categorias de casa e mobiliário e tecnologia.
- Investir em venda cruzada.
- Expandir sellers em categorias com menor cobertura.
- Preservar a qualidade da experiência do cliente.

### Paraná e Santa Catarina

- Criar campanhas segmentadas por categoria.
- Ampliar o sortimento disponível.
- Atrair sellers complementares.
- Monitorar avaliação média e experiência logística.

### Minas Gerais

- Desenvolver categorias já consolidadas.
- Trabalhar recompra e aumento do ticket médio.
- Replicar estratégias de mercados mais maduros.

### Rio de Janeiro

- Investigar as causas da menor nota média.
- Priorizar retenção e recompra.
- Trabalhar aumento de ticket.
- Melhorar a experiência antes de ampliar agressivamente os investimentos.

### Paraíba

- Realizar campanhas-piloto.
- Testar categorias líderes.
- Medir conversão, pedidos e receita incremental.
- Escalar apenas após validação da demanda.

## Conclusão

O potencial de crescimento da Olist não está distribuído de forma homogênea entre estados e categorias.

São Paulo se destaca por combinar escala, volume de pedidos e crescimento relevante. Paraná e Santa Catarina apresentam oportunidades de expansão por combinarem crescimento consistente com espaço para ampliar sua presença comercial. Minas Gerais representa uma oportunidade de crescimento sustentado, enquanto o Rio de Janeiro demanda ações de eficiência, retenção e melhoria da experiência.

No nível categórico, casa e mobiliário e tecnologia aparecem como as principais alavancas de receita. Entretanto, como o mix varia entre as UFs, recomenda-se uma estratégia regionalizada em vez de uma abordagem uniforme para todo o país.

A recomendação final é combinar:

1. Expansão em estados com escala e crescimento.
2. Desenvolvimento de categorias líderes.
3. Campanhas-piloto em mercados emergentes.
4. Aumento de ticket e recompra em mercados maduros.
5. Monitoramento contínuo da satisfação e da capacidade operacional.

> A Olist não deve buscar crescimento de forma uniforme. A maior oportunidade está em combinar estados com potencial comprovado, categorias de alta relevância e uma operação capaz de sustentar uma boa experiência do cliente.

## Limitações

As conclusões devem ser interpretadas considerando algumas limitações:

- A base analisada é histórica, compreendendo aproximadamente 2016 a 2018.
- Não foram incorporados dados de margem ou rentabilidade.
- Não foram avaliados custos logísticos por UF.
- Não foram considerados investimentos em mídia ou aquisição de clientes.
- Estados com poucos pedidos podem apresentar crescimento percentual volátil.
- A nota média não identifica sozinha a causa dos problemas de satisfação.
- A quantidade de sellers não representa necessariamente produtividade.
- A análise identifica associações, mas não comprova causalidade.

## Próximos passos

Para aprofundar a análise, recomenda-se:

- Incorporar margem e lucro por estado e categoria.
- Avaliar custo logístico por região.
- Medir custo de aquisição de clientes.
- Acompanhar recompra e retenção.
- Monitorar desempenho dos sellers.
- Investigar os fatores associados às avaliações baixas.
- Realizar campanhas-piloto em PR, SC e PB.
- Comparar receita antes e depois das campanhas.
- Atualizar o painel com dados mais recentes.

## Estrutura do repositório

```text
.
├── README.md
├── dashboard/
│   └── dashboard_olist.pbix
├── relatorio/
│   ├── relatorio_executivo.docx
│   └── relatorio_executivo.pdf
├── imagens/
│   ├── visao_geral.png
│   ├── crescimento_receita.png
│   ├── receita_por_uf.png
│   ├── uf_categoria.png
│   └── logistica_satisfacao.png
└── dados/
    └── README.md
```

> A estrutura acima pode ser ajustada de acordo com os arquivos efetivamente publicados no repositório.

## Tecnologias utilizadas

- Power BI.
- DAX.
- Modelagem dimensional.
- Power Query.
- Microsoft Word.
- Git e GitHub.

## Como visualizar o projeto

### Dashboard

1. Baixe o arquivo `.pbix` disponível neste repositório.
2. Abra o arquivo utilizando o Power BI Desktop.
3. Atualize os caminhos das fontes de dados, caso necessário.
4. Explore as páginas e utilize os filtros disponíveis.

### Relatório

O relatório executivo está disponível nos formatos:

- DOCX.
- PDF.

## Reprodutibilidade

Para reproduzir o projeto:

1. Obtenha os arquivos da base pública Olist.
2. Importe os dados para o Power BI.
3. Configure os relacionamentos entre fatos e dimensões.
4. Crie as medidas DAX.
5. Reproduza as páginas analíticas.
6. Valide os indicadores gerais.
7. Compare os resultados por UF, categoria e período.

## Autor

**Guilherme Castilho**

Pós-Tech em Data Analytics — FIAP

## Licença e dados

Este projeto foi desenvolvido para fins acadêmicos.

Os dados utilizados pertencem à base pública Brazilian E-Commerce Public Dataset by Olist. Consulte os termos de uso e a fonte original antes de reutilizar os dados em projetos comerciais.

## Referências

- Olist — Brazilian E-Commerce Public Dataset.
- FIAP — Pós-Tech em Data Analytics.
- Power BI — Microsoft.
