---
name: ai-video-animation
description: Produza vídeos com animação real de personagens 2D e geração de vídeo por IA usando os repositórios open-source globais em ~/Projetos/ai-video-repos (AnimatedDrawings, ToonCrafter, LivePortrait, Wan2.1 e LTX-Video), fora do fluxo de motion graphics em HTML/SVG/GSAP. Use quando o usuário pedir animação orgânica de mascote, rigging 2D com deformação de malha, interpolação cartoon entre keyframes, animação facial ou Image-to-Video/Text-to-Video por IA.
---

# AI Video & Character Animation (Repositórios Globais)

Esta skill orienta qualquer agente a usar a biblioteca global de geração de vídeo e animação real instalada em `~/Projetos/ai-video-repos/` (independente do projeto atual).

## Repositórios disponíveis

| Repositório | Caminho local | Especialidade | Hardware necessário |
| :--- | :--- | :--- | :--- |
| **AnimatedDrawings** *(Meta AI)* | `~/Projetos/ai-video-repos/AnimatedDrawings` | Rigging 2D automático + deformação real de malha (pular, acenar, andar, dançar) a partir de um PNG 2D | **CPU local** (sem GPU NVIDIA) |
| **ToonCrafter** | `~/Projetos/ai-video-repos/ToonCrafter` | Interpolação generativa 2D/cartoon entre quadro inicial e quadro final | GPU NVIDIA (12–24 GB VRAM) ou nuvem gratuita (Colab/Kaggle/HF Spaces) |
| **LivePortrait** *(KlingAI)* | `~/Projetos/ai-video-repos/LivePortrait` | Transferência de expressões faciais (olhos, piscadas, sorriso, cabeça, fala) para personagem/retrato | GPU NVIDIA (6–8 GB VRAM) ou nuvem gratuita |
| **Wan2.1** *(Alibaba, Apache 2.0)* | `~/Projetos/ai-video-repos/Wan2.1` | Image-to-Video (I2V) e Text-to-Video (T2V) de alta fidelidade com licença comercial livre | GPU NVIDIA (8–24 GB VRAM) ou nuvem gratuita |
| **LTX-Video** *(Lightricks)* | `~/Projetos/ai-video-repos/LTX-Video` | Image-to-Video otimizado para velocidade e consistência entre cenas | GPU NVIDIA (8–16 GB VRAM) ou nuvem gratuita |

## Regra obrigatória antes de executar

1. **Verifique o hardware disponível antes de escolher o pipeline:**
   ```bash
   nvidia-smi || lspci | grep -iE 'vga|3d|display'
   free -h
   ```
2. **Roteamento por hardware:**
   - **Sem GPU NVIDIA (apenas CPU / GPU integrada):**
     - Use **`AnimatedDrawings`** localmente para animação 2D real de mascotes e personagens (rigging + deformação de malha com `.bvh`).
     - Para `Wan2.1`, `LTX-Video`, `ToonCrafter` ou `LivePortrait`, **não tente rodar inferência pesada em CPU com pouca RAM**; gere um notebook/script pronto para **Google Colab**, **Kaggle** ou **Hugging Face Spaces (ZeroGPU)** e faça a pós-produção/montagem final localmente com `ffmpeg`.
   - **Com GPU NVIDIA (CUDA >= 8 GB VRAM):**
     - Execute diretamente no ambiente Python (`.venv`) do repositório escolhido.

## Matriz de decisão (qual repositório escolher)

- **Mascote/personagem 2D de corpo inteiro fazendo ações (pular, acenar, dançar, andar) sem GPU:** `AnimatedDrawings`.
- **Animação facial expressiva (piscar, sorrir, falar, olhar) mantendo 100% da identidade do rosto:** `LivePortrait`.
- **Animação estilo desenho tradicional ligando pose A -> pose B desenhadas:** `ToonCrafter`.
- **Cena completa Image-to-Video (ilustração ou keyframe virando vídeo cinematográfico/estilizado):** `Wan2.1` (máxima fidelidade, Apache 2.0) ou `LTX-Video` (mais rápido).
- **Pipeline híbrido recomendado:** gere clipes curtos (2–5 s) de personagem/cena com um dos repositórios acima e finalize a montagem, trilha sonora, SFX e exportação vertical/horizontal com `ffmpeg`.

## Fluxo de execução padrão

1. **Preparar assets de entrada:**
   - Personagem 2D: PNG com fundo transparente (`RGBA`), pose frontal clara e membros separados (para `AnimatedDrawings`) ou keyframes em proporção exata do destino (`9:16`, `16:9` ou `1:1`).
2. **Gerar os clipes brutos:**
   - Localmente (`AnimatedDrawings`) ou via notebook/API de GPU na nuvem (`Wan2.1`, `LTX-Video`, `ToonCrafter`, `LivePortrait`).
3. **Montar e mixar áudio localmente com `ffmpeg`:**
   ```bash
   ffmpeg -y -i clipe_video.mp4 -i trilha_mix.wav \
     -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 2 \
     -movflags +faststart -shortest saida_final.mp4
   ```

## Critérios de validação (obrigatórios antes de entregar)

Antes de declarar o vídeo pronto, valide sempre:
1. **Metadados e integridade:**
   ```bash
   ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 saida_final.mp4
   ffmpeg -v error -i saida_final.mp4 -f null -
   ```
2. **Inspeção visual por folha de contato:**
   ```bash
   ffmpeg -y -v error -i saida_final.mp4 -vf "fps=1,scale=360:-1,tile=4x4" -frames:v 1 -q:v 3 contact_sheet.jpg
   ```
   Abra `contact_sheet.jpg` e confira se não há deformação quebrada, cortes errados ou perda de identidade do personagem.
