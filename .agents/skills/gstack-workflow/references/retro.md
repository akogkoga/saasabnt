# Modo: `retro` (Retrospectiva de Engenharia)

Use para gerar uma retrospectiva semanal (ou de uma janela de tempo específica) baseada em fatos do histórico Git.

## 1. Definição da janela e escopo
- Defina o período (padrão: últimos 7 dias; ou 14/30 dias conforme pedido) e o repositório (ou lista de repositórios autorizados).
- Se o histórico estiver incompleto ou raso (shallow clone), informe a limitação no relatório.

## 2. Coleta de métricas Git
Use comandos somente leitura (`git log`) para levantar dados objetivos na janela escolhida:
- Total de commits, autores ativos, linhas adicionadas/removidas e arquivos alterados.
- Distribuição por tipo de trabalho (features, fixes, refactors, testes, docs, infra).
- **Hotspots**: arquivos ou diretórios modificados repetidamente no período.
- **Tamanho das entregas**: distribuição de tamanho de commits/PRs (identificar mudanças monolíticas de alto risco).
- **Padrões de sessão e foco**: concentração vs. troca constante de contexto entre áreas diferentes.

## 3. Tendências e dívida de atalhos
- Quando houver janela >= 14 dias ou histórico comparável, compare o período atual com o anterior.
- Destaque sinais de atalhos acumulados: commits sucessivos de hotfix no mesmo arquivo, testes desativados/pulados, TODOs/FIXMEs novos sem acompanhamento.

## 4. Narrativa acionável
Apresente um relatório direto, sem preenchimento genérico:
- **Resumo numérico da janela** (tabela curta)
- **Principal entrega do período** (com referência a commits/módulos)
- **Hotspots e riscos observados**
- **3 aprendizados concretos** sustentados pelos dados
- **3 ajustes práticos para o próximo ciclo** (cada um verificável)

Nunca invente métricas que não saíram do `git log`. Se um dado não existir (ex.: PRs sem referência no histórico), registre como indisponível.
