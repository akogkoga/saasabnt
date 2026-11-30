# Modo: `cso` (Auditoria de Segurança Baseada em Evidências)

Use para auditar segurança, mapear superfície de ataque e revisar vulnerabilidades com rigor de evidência (sem alarmismo genérico e sem declarar "seguro" sem prova).

## 1. Modelo da aplicação e escopo
- Identifique o tipo de sistema (web, API, CLI, mobile, biblioteca), fronteiras de confiança, tipos de usuário/papéis e dados sensíveis manipulados.
- Delimite exatamente quais arquivos, módulos e dependências estão no escopo da auditoria.

## 2. Censo da superfície de ataque
Mapeie os pontos reais no código:
- Entradas externas (rotas HTTP, parâmetros, uploads, webhooks, argumentos CLI, arquivos lidos, mensagens de fila).
- Autenticação, sessões, tokens, controle de acesso (RBAC/ABAC) e isolamento multi-tenant.
- Persistência e consultas (SQL, NoSQL, ORM, filesystem, comandos shell, deserialização).
- Segredos, variáveis de ambiente, logs e dependências de terceiros.
- Integrações externas, SSRF, CORS, CSP, cabeçalhos de segurança e limites de taxa.

## 3. Análise orientada a evidência
Para cada suspeita, verifique o fluxo completo da fonte (source) até o destino (sink) no código real:
- Confirme se existe sanitização, validação ou barreira de controle no caminho.
- **Rubrica de evidência**: reporte um achado apenas quando houver caminho concreto observável (arquivo, linha, condição de disparo e impacto real). Separe claramente:
  - **Confirmado no código** (com prova direta)
  - **Hipotético / depende de configuração externa** (ex.: proxy, IAM, variáveis de produção não visíveis no repo)

## 4. Desafio independente
- Reavalie cada achado crítico/alto perguntando: *"Um invasor consegue realmente alcançar esse ponto? Há controle compensatório em outra camada?"*
- Descarte falsos positivos antes de apresentar o relatório.

## 5. Relatório e plano de correção
Ordene os achados por severidade (`Crítico`, `Alto`, `Médio`, `Baixo`):
- Localização exata (`arquivo:linha`)
- Cenário concreto de exploração e impacto
- Correção mínima recomendada e teste que confirma a mitigação
- Lista explícita do que ficou fora de escopo ou não pôde ser verificado estaticamente
