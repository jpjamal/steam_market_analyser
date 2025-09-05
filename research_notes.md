
## Pesquisa e Análise da API Steam Market

### Limitações da API Oficial
- Não existe uma API oficial pública para o Mercado da Comunidade Steam. As APIs disponíveis são para outras funcionalidades da Steam (ex: dados de jogos, inventário de usuários).
- O acesso aos dados do mercado geralmente envolve a simulação de requisições web ou o uso de APIs não oficiais/serviços de terceiros.

### Limites de Taxa (Rate Limits)
- Os limites de taxa são uma preocupação significativa. As informações variam, mas há menções de:
    - Cerca de 20 requisições por minuto por IP para `steamcommunity.com` (onde o mercado está hospedado).
    - 100.000 requisições por dia para a Steam Web API geral (que não é o mercado).
    - O mercado em si parece ter limites mais rigorosos, com usuários relatando bloqueios por excesso de requisições.
- A Valve pode reduzir os limites de requisição a qualquer momento, como ocorreu em Outubro de 2023 para consultas de inventário.

### Serviços de Terceiros
- `steamapis.com` e `steamwebapi.com` são serviços de terceiros que fornecem dados do mercado. Eles parecem ser legítimos e podem contornar os limites de taxa usando sua própria infraestrutura.
- **Consideração:** O usuário especificou que a solução deve ser "tudo free". Esses serviços podem ter custos associados ou planos gratuitos limitados.

### Abordagem Sugerida (considerando "tudo free")
- A abordagem mais viável, sem custos, é a raspagem (scraping) direta do site do Mercado Steam.
- Para evitar timeouts e bloqueios, será crucial implementar:
    - **Atrasos (delays) significativos** entre as requisições.
    - **Rotação de User-Agents** para simular diferentes navegadores.
    - **Possível uso de proxies** (embora proxies gratuitos possam ser lentos e não confiáveis).
    - **Cache de dados** para evitar requisições repetidas para os mesmos itens.
- Será necessário analisar a estrutura HTML do Mercado Steam para extrair as informações relevantes (preço, volume de vendas, etc.).

### Próximos Passos
- Investigar bibliotecas Python para scraping (ex: `requests`, `BeautifulSoup`, `Selenium`).
- Entender como a Steam carrega os dados do mercado (AJAX, JavaScript) para garantir que o scraping seja eficaz.
- Definir uma estratégia de coleta de dados que respeite os limites da Steam e evite bloqueios.

