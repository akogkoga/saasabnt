---
name: openmontage
description: Use o OpenMontage instalado localmente para produzir ou editar vídeos por seus pipelines, analisar referências e consultar ferramentas e provedores disponíveis. Use quando o usuário pedir OpenMontage ou escolher esse sistema de produção.
license: MIT
metadata:
  source: https://github.com/calesthio/OpenMontage
  upstream-commit: 9327439db69021ab4b0e2776729bf3b58fdb5a87
---

# OpenMontage local

Instalação deste usuário:
`$HOME/Documents/Codex/2026-10-07/vou-te-passar-alguns-repositorios-para/outputs/repositorios/OpenMontage`

Leia AGENT_GUIDE.md nesse diretório antes de executar um fluxo do OpenMontage.
Leia PROJECT_CONTEXT.md quando precisar do mapa de arquitetura. Os caminhos
relativos desses documentos referem-se à instalação, não ao projeto onde a
skill foi invocada. Não aplique as instruções do OpenMontage a pedidos alheios.

Use `.venv/bin/python` da instalação. Acrescente
`$HOME/.local/bin` e `.venv/bin` da instalação ao PATH do processo
para descobrir Bun, FFmpeg, FFprobe e Piper; Node.js e npm já estão no ambiente do Codex. Execute os comandos
pertinentes a partir da raiz de instalação. A skill aponta para o sistema
completo, incluindo seus pipelines e skills locais; não presume que os
provedores externos estejam configurados.

Para descoberta de ferramentas, use o registro e o preflight do próprio
OpenMontage; consulte a cobertura realmente anunciada. A produção deve seguir
o pipeline selecionado, seus diretores de etapas, schemas e checkpoints.
Antes de geração, leia as skills de tecnologia apontadas por agent_skills em
`.agents/skills/` da instalação. Respeite o pedido e as decisões já tomadas.

Identifique o diretório de saída solicitado antes de produzir conteúdo e
preserve projetos existentes. Uma instalação de dependências não autoriza
custos ou criação de credenciais: use provedores disponíveis conforme a escolha
do usuário, mostrando opções locais quando cabíveis. Não prometa equivalência
entre geração paga e substituições locais.

Ao concluir, entregue os caminhos dos vídeos e artefatos, as verificações feitas
e eventuais limitações. Um teste local de renderização não comprova provedores
remotos nem todas as tecnologias opcionais.

## Vozes locais instaladas

Modelos em `assets/piper-voices/` da instalação: `pt_BR-faber-medium.onnx`
(português) e `en_US-lessac-medium.onnx` (inglês). Ao chamar Piper ou
piper_tts, forneça o caminho absoluto do modelo pertinente no campo model.
