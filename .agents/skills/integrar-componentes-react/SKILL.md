---
name: integrar-componentes-react
description: Selecione, inspecione e integre componentes de shadcn/ui, Magic UI, Aceternity UI, 21st.dev e Libraries.dev em projetos React. Use quando o pedido envolve um registro de componentes, um bloco de UI copiado para o repositório ou um efeito dessas bibliotecas.
---

# Integrar componentes React

1. Leia o manifesto, o lockfile, as primitivas de UI, os tokens e `components.json` da aplicação que receberá o componente. Em um monorepo, determine o diretório de execução do CLI e as convenções dos imports desse app.
2. Escolha o item pela necessidade e pela compatibilidade. Abra [registros e dependências](references/registros.md) para decidir entre as fontes. Use as primitivas já adotadas para formulários, menus e overlays. Para efeitos visuais, confira as entradas exigidas e a alternativa estática.
3. Consulte a documentação e pré-visualize o código do item antes de adicioná-lo. Confira licença, arquivos afetados, dependências registradas e mudanças no CSS global. Use a versão do CLI compatível com o projeto e o gerenciador indicado pelo lockfile. Em atualizações, examine o diff e preserve os ajustes locais.
4. Adapte o componente aos tokens, à API e aos estados da aplicação. Em componentes interativos, confira foco, teclado, fechamento quando aplicável e equivalência entre toque e ponteiro. Em componentes animados, teste preferência de movimento reduzido e confira se a versão estática preserva leitura e ação.
5. Rode os checks existentes e teste a instância na rota real, em desktop e mobile. Registre os componentes integrados, os arquivos e as dependências adicionadas.

Se o CLI, MCP ou catálogo estiver indisponível, faça a comparação com as páginas públicas e a stack existente. Identifique até onde a evidência chegou e valide o comportamento que pode ser testado localmente.
