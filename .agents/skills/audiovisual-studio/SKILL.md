---
name: audiovisual-studio
description: Produza vídeos narrados, promos e motion graphics pelo estúdio local OpenMontage e MotionMaxxing, usando Piper em português ou áudio autorizado externo/VoiceStudio remoto, com sincronização medida e exportação MP4.
---

# Estúdio audiovisual local

Leia `~/.config/codex-av-studio/config.json` para localizar instalações e ferramentas. Execute `scripts/studio.py` com o Python `.venv/bin/python` do OpenMontage. Não copie credenciais para artefatos; o backend remoto lê sua chave apenas da variável indicada.

Selecione ferramentas pelo briefing; não execute os três projetos em toda tarefa. Use a skill `openmontage`, seu AGENT_GUIDE, o preflight real e a pipeline pertinente para produção. Use MotionMaxxing para direção/animação quando fizer sentido, lendo SKILL.md e references/tools.md na instalação indicada. O workflow é Briefing → Roteiro → Storyboard → Narração → Animação → Sincronização → Trilha/mixagem → Renderização → Revisão → Exportação. Registre decisões, proveniência e checkpoints; uma autorização de teste autônomo não autoriza publicação nem gastos futuros.

Neste notebook, priorize uma tarefa de geração/render por vez, 1280×720, 30 fps, um navegador isolado e render sem shutter/subframes/3D. Feche o navegador ao terminar. VoiceStudio Electron não foi instalado por falta de margem de RAM; o backend remoto é uma opção preparada, ainda não validada contra um servidor real.

## Voz e sincronização

- Piper usa a voz pt_BR-faber-medium já existente. `narrate --script roteiro.txt --out assets/audio/vo --provider piper` gera WAV, `narration.lines.json` e `alignment.json`. Uma frase por linha. Os tempos vêm das amostras concatenadas e da detecção de silêncio; são alinhamentos **de frases**, não palavras. Atualize o storyboard depois de medir a duração.
- Para WAV do VoiceStudio ou outro fornecedor autorizado, use `import-audio --input voz.wav --out assets/audio/voz.wav --license "licença/consentimento documentado" --provider voicestudio`. Não modifique Piper, ElevenLabs nem o registro upstream. Inclua o áudio no asset_manifest da pipeline e use o `audio_mixer`/`video_compose` existentes.
- Para render sincronizado por palavra, obtenha palavras por transcrição/alinhamento real (por exemplo VoiceStudio `verbose_json` + word granularities em servidor configurado). `sync-words --input voz.words.json --out beats.json --provenance transcription` reutiliza o sync.mjs original e recusa estimativas e frases disfarçadas de palavras. Sem alinhamento de palavras, anime por frase e informe a limitação.
- A opção `--provider voicestudio` só funciona depois da configuração remota explícita: engine instalado, voz licenciada/autorizada e `voice_authorized=true`. Não há fallback para OpenAI/ElevenLabs nem download automático de modelos. Leia [references/remote.md](references/remote.md) antes de conectar.

## Animação e finalização

MotionMaxxing aceita WAV externo em `render.mjs --audio` e `mix.py --vo`; o caminho local não precisa do voice.py/ElevenLabs. Reutilize seu runtime e renderer sem alterar os scripts originais. Gere o MP4 visual com render.mjs; misture narração e trilha com o registro OpenMontage (`studio.py tool audio_mixer --input mix.json`) e componha com `video_compose`, passando o WAV mixado e `compose_target` 1280×720. O wrapper só permite ferramentas locais selecionadas.

A trilha deve ser própria, licenciada ou fornecida com autorização. `music-test` produz apenas uma base sintética original para teste; não é um substituto equivalente de música generativa profissional. Não chame APIs pagas por haver chave instalada. Novos modelos exigem aprovação com tamanho e licença. Finalize com `studio.py export --input composto.mp4 --out final.mp4`: preserva H.264 e padroniza áudio AAC estéreo de 48 kHz. Os wrappers exigem destinos explícitos e recusam sobrescrever arquivos existentes.

Confira o MP4 com ffprobe, decodificação completa, frames e áudio. Use look.py/lint.mjs quando aplicar MotionMaxxing; reporte os gates realmente computados e suas falhas. Entregue MP4 e fonte editável, com ressalvas concretas sobre sincronização e revisão auditiva. Não certifique qualidade apenas pela presença de streams.
