# Registros e dependências

| Origem | Uso |
| --- | --- |
| [shadcn/ui](https://ui.shadcn.com/docs) | Primitivas, composição e CLI. Confira se o projeto usa Base UI ou Radix antes de copiar APIs de trigger. A skill `shadcn` cobre o contexto do CLI e dos presets. |
| [Magic UI](https://magicui.design/docs/mcp) | Efeitos React e Tailwind. A documentação oferece o registro `@magicui` em `https://magicui.design/r/{name}.json` através do MCP shadcn. |
| [Aceternity UI](https://ui.aceternity.com/installation) | Seções e efeitos para marketing. Acrescente `@aceternity` com `https://ui.aceternity.com/registry/{name}.json` quando o projeto usar o registro público. Confira requisitos do item e planos para recursos Pro. |
| [21st.dev](https://21st.dev/mcp) | Busca entre contribuições da comunidade. Leia a origem, o código e a licença do item. O MCP oficial do Codex usa `API_KEY_21ST`. |
| [Libraries.dev](https://libraries.dev/skill) | Efeitos de interface, carregamento, imagem e voz. Use a skill `libraries-dev` para ver as opções por implementação. Para os recursos baseados em modelos, consulte a licença específica e o suporte do runtime. |

Mescle registros em `components.json` sem sobrescrever os presentes. Em apps sem shadcn, avalie os requisitos do componente e reaproveite as convenções da própria stack.

## Inspecionar registros sem instalar

No diretório do app, execute `view` ou `add --dry-run` com a versão de CLI já adotada. A versão atual do [CLI shadcn](https://ui.shadcn.com/docs/cli) documenta `--dry-run` para a lista de arquivos e `--diff` para mudanças em arquivos existentes. Se uma versão antiga não oferecer essas opções, leia o item e seus imports e compare em uma cópia temporária do app. Observe `files`, `registryDependencies`, dependências npm, aliases e alterações de CSS. Só adicione o item ao projeto quando o pedido incluir implementação.

| Projeto | Escolha inicial | Evidência a conferir |
| --- | --- | --- |
| Formulário ou diálogo em app que já usa shadcn | Radix ou Base UI conforme a configuração existente | Label, erro, teclado, Escape, foco de retorno, tokens e estados. Confira a composição em `rules/forms.md` ou `rules/composition.md` na skill shadcn. |
| Marketing com um mapa de integrações | [Animated Beam](https://magicui.design/docs/components/animated-beam) | Referências dos elementos, redimensionamento, leitura do diagrama sem movimento e dados reais. |
| Hero com realce localizado | [Spotlight](https://ui.aceternity.com/components/spotlight) | Custo do efeito, contraste sobre o texto e estado estático. Prefira manter o destaque longe do texto quando interferir na leitura. |
| Busca de opção por problema e stack | [21st.dev](21st-dev.md) | Confira o autor do item e a diferença entre buscar, obter código, gerar e publicar. |
| Estados de geração, espera e voz | [Libraries.dev](https://libraries.dev/skill) | Use a matriz e os testes por efeito em `references/cenarios.md` da skill libraries-dev. |

Exemplo de triagem. Se o app já tem Dialog com teclado e tema, aproveite-o para filtros avançados. Uma galeria pode fornecer o refinamento visual da superfície e uma biblioteca pode fornecer o fundo, mantendo a interação no componente que já existe.
