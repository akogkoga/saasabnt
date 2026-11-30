---
name: animation-repos
description: Roteador universal para os 18 repositórios open-source de animação, motion graphics, 2D Canvas/SVG, partículas, GIF e 3D instalados em ~/Projetos/animation-repos (remotion-skills, motion-canvas, motion, ola, anime, manim, shifty, two.js, lottie-web, TweenJS, lume, gifenc, konva, blender, three.js, godot, Babylon.js e Proton). Use para escolher rapidamente o repositório certo, consultar código-fonte/exemplos locais ou acionar as skills oficiais do Remotion sem duplicar trabalho com GSAP/OpenMotion/Three.js já instalados.
---

# Animation Repos (Biblioteca Global e Roteador)

Esta skill orienta qualquer agente a aproveitar a biblioteca global de repositórios de animação em `~/Projetos/animation-repos/` (independente do projeto atual), roteando cada demanda para a ferramenta certa sem retrabalho.

> **Índice completo:** `~/Projetos/animation-repos/README.md`

## Matriz de decisão (qual repositório escolher)

| Necessidade do projeto | Repositório recomendado | Alternativa já instalada no ambiente |
| :--- | :--- | :--- |
| **Vídeo programático em React (promos, legendas, SaaS, mapas)** | `remotion-skills` (14 skills oficiais `remotion-*`) | `openmotion*`, `motionmaxxing`, `audiovisual-studio` |
| **Vídeo técnico/explicativo de código ou diagramas** | `motion-canvas` (TS/Canvas) ou `manim` (Python) | — |
| **Micro-interações e animações de UI em React/Web** | `motion` (`motiondivision/motion`) ou `anime` | `gsap-*`, `web-animation`, `vercel-react-view-transitions` |
| **Interpolação numérica / tweening ultraleve** | `ola` ou `shifty` (ou `TweenJS` para Canvas legado) | — |
| **Gráficos vetoriais 2D (SVG/Canvas/WebGL)** | `two.js` ou `konva` (Canvas interativo com camadas) | — |
| **Animações After Effects / Lottie JSON na web** | `lottie-web` | — |
| **Sistemas de partículas (2D/3D)** | `Proton` | — |
| **Exportar GIF leve direto de frames Canvas/Node** | `gifenc` | `ffmpeg` |
| **3D declarativo via HTML/Web Components** | `lume` | — |
| **3D WebGL/WebGPU interativo** | `three.js` (exemplos/addons) ou `Babylon.js` | `threejs-*`, `spatial-webgl`, `tsl-materials` |
| **Scripting 3D offline / Game Engine** | `blender` (API `bpy`) ou `godot` (GDScript) | — |
| **Rigging 2D de mascote ou vídeo generativo IA** | *(fora desta pasta)* | `ai-video-animation` (`~/Projetos/ai-video-repos/`) |

## Mapa de caminhos locais (`~/Projetos/animation-repos/`)

- `remotion-skills` — `remotion-dev/skills` (skills `remotion-*` já linkadas globalmente)
- `motion-canvas` — `motion-canvas/motion-canvas`
- `motion` — `motiondivision/motion`
- `ola` — `franciscop/ola`
- `anime` — `juliangarnier/anime`
- `manim` — `ManimCommunity/manim`
- `shifty` — `jeremyckahn/shifty`
- `two.js` — `jonobr1/two.js`
- `lottie-web` — `airbnb/lottie-web`
- `TweenJS` — `CreateJS/TweenJS`
- `lume` — `lume/lume`
- `gifenc` — `mattdesl/gifenc`
- `konva` — `konvajs/konva`
- `blender` — `blender/blender`
- `three.js` — `mrdoob/three.js`
- `godot` — `godotengine/godot`
- `Babylon.js` — `BabylonJS/Babylon.js`
- `Proton` — `drawcall/Proton`

## Regras de uso prático

1. **Não reinvente nem funda bibliotecas:** use cada repositório como referência de API, exemplos oficiais ou dependência via `npm`/`pip` no projeto alvo.
2. **Respeite o hardware local (Intel HD 520, ~3,7 GiB RAM):**
   - Bibliotecas JS/TS (`motion`, `anime`, `ola`, `shifty`, `two.js`, `konva`, `lottie-web`, `gifenc`, `Proton`, `lume`, `three.js`, `Babylon.js`, `motion-canvas`) e `manim` (qualidade `-ql`/`-qm`) funcionam localmente.
   - Para `blender` e `godot`, **não compile o código-fonte C++ localmente**; use os repositórios para consultar APIs/shaders/exemplos e rode binários oficiais quando necessário.
3. **Skills oficiais do Remotion:** quando a tarefa envolver Remotion, consulte diretamente as skills `remotion-*` (ex.: `remotion-best-practices`, `remotion-create`, `remotion-captions`, `remotion-render`) em vez de adivinhar APIs.

## Critérios de validação

Antes de entregar uma animação ou integração usando qualquer um desses repositórios:
1. Confirme que as versões/imports seguem a API atual verificada no repositório local ou `package.json`/`pyproject.toml` do projeto.
2. Valide renderização/build sem erros de console ou typecheck.
3. Para saídas de vídeo/GIF (`manim`, `motion-canvas`, `remotion`, `gifenc`), valide duração, FPS e integridade com `ffprobe` ou inspeção visual.
