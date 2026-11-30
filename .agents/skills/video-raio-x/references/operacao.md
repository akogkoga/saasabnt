# Operação local

O helper precisa de Python 3, FFmpeg e FFprobe. Pillow é opcional para folhas de contato: sem ele, PNGs e manifestos continuam disponíveis e as imagens devem ser mostradas individualmente. Não há transcrição, download ou chamada de rede no script.

Use caminhos absolutos e argumentos entre aspas. Substitua os exemplos pelos caminhos reais. `SKILL_DIR` é o diretório desta skill; `JOB` é um diretório novo em `work/`; `DELIVERY` é um diretório novo em `outputs/`.

```bash
python3 "$SKILL_DIR/scripts/video_frames.py" scan "/caminho/video.mp4" --out "$JOB"
python3 "$SKILL_DIR/scripts/video_frames.py" export --job "$JOB" --scenes "$JOB/candidatos.json" --out "$JOB/preliminar"
python3 "$SKILL_DIR/scripts/video_frames.py" sample --job "$JOB" --every 1 --out "$JOB/amostragem"
```

`scan` decodifica o vídeo para inventariar os timestamps e propor cortes por diferença visual. O limiar inicial é 0.30; `--threshold 0.15` pode encontrar cortes sutis, mas também falsos positivos. Não trata a lista como definitiva. Não exige duração mínima: planos rápidos continuam elegíveis. `sample` amostra por tempo medido e inclui o último quadro; não prova que nenhum corte ocorreu entre as amostras. Para movimentos rápidos ou dúvidas, diminuir `--every` ou usar `--start-frame N --end-frame M --every-frame 1` num intervalo curto; o último limite é exclusivo.

Copie `candidatos.json` para `cenas.json` e revise-o. Cada objeto contém `start_frame` e `end_frame_exclusive` inteiros, com índice inicial 0. A lista deve cobrir do primeiro ao último quadro uma única vez, em ordem. Exemplo de formato (não copiar estes números para outro vídeo):

```json
[
  {"start_frame": 0, "end_frame_exclusive": 30},
  {"start_frame": 30, "end_frame_exclusive": 75}
]
```

Na revisão, separar cortes reais ignorados e unir falsos cortes. O campo `index` das amostras corresponde ao índice de quadro usado nessa lista. Para cada limite, inspecionar pelo menos o par último/primeiro quadro e seu entorno. Transições graduais exigem descrição própria no relatório.

```bash
python3 "$SKILL_DIR/scripts/video_frames.py" export --job "$JOB" --scenes "$JOB/cenas.json" --out "$DELIVERY"
```

`export` escolhe por índice os quadros exatos, sem estimar por FPS médio. Gera `ancoras/cena-0001-inicio.png`, `ancoras/cena-0001-fim.png` etc., `cenas.csv`, `manifesto.json`, `galeria.md` e folhas de contato paginadas de até 12 cenas. PNGs individuais mantêm a resolução de apresentação do vídeo. As folhas de contato são miniaturas rotuladas; consultar os PNGs para detalhes. O script rejeita saídas não vazias para evitar mistura de execuções e verifica se o arquivo de entrada não mudou desde o inventário. Não escreve por cima da mídia de entrada.

O tempo 0 é o timestamp do primeiro quadro exibido. `manifesto.json` guarda o offset original, timestamps de abertura/último quadro e fim exclusivo. A duração do último quadro vem do contêiner/quadros quando disponível, com estimativa pelo intervalo anterior apenas como fallback explicitado. Áudio, legendas ou transcrições externas precisam ser alinhados a essa mesma origem; conferir offset e drift ouvindo pontos no início e no fim.

Para obter áudio de trabalho quando houver uma trilha acessível:

```bash
ffmpeg -nostdin -i "/caminho/video.mp4" -map 0:a:0 -ac 1 -ar 16000 "$JOB/audio.wav"
```

Esse WAV não é uma transcrição. Conferir se existe ferramenta de ASR e modelo local antes de escolhê-los; não presumir que estão instalados. Não sintetizar uma voz para substituir o áudio de origem.

Nesta máquina, caso continuem disponíveis, o ambiente isolado Faster Whisper e o modelo multilíngue `tiny` estão em `$HOME/Documents/Codex/tools/video-raio-x-asr` e `$HOME/Documents/Codex/tools/video-raio-x-asr-models`. O helper a seguir roda na CPU, converte o áudio com FFmpeg, carrega o modelo somente do disco e salva JSON não revisado em `work/`:

```bash
HF_HUB_OFFLINE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  $HOME/Documents/Codex/tools/video-raio-x-asr/bin/python \
  "$SKILL_DIR/scripts/transcrever_audio.py" "/caminho/video.mp4" \
  --model-dir $HOME/Documents/Codex/tools/video-raio-x-asr-models \
  --out "$JOB/falas-automaticas.json"
```

Adicione `--language pt` quando o áudio estiver em português; omita para detectar idioma. O resultado pode conter erros, inclusive em números, nomes e trechos curtos, e não separa interlocutores. Conferir contra o áudio quando possível, deixar explícito quando não for possível, e alinhar aos timestamps visuais. Se o ambiente ou modelo não existir, não baixá-los automaticamente.

Para link de rede social compatível, somente se `yt-dlp` estiver disponível e o ambiente permitir obter a mídia:

```bash
yt-dlp --no-playlist --max-downloads 1 -o "$JOB/origem.%(ext)s" -- "URL_FORNECIDA_PELO_USUARIO"
```

Se o acesso falhar por login, indisponibilidade ou rede, explicar a limitação e pedir o arquivo. Não extrair cookies ou instalar alternativas automaticamente.

Para empacotar a entrega, usar `zipfile` do Python com caminhos relativos. Incluir relatório, galeria, limites, âncoras e folhas de contato; excluir o próprio ZIP, intermediários e vídeo de origem. Criar primeiro o pacote em `work/` e movê-lo para `outputs/` quando estiver completo.

Referência do detector: [documentação oficial de filtros FFmpeg — select e showinfo](https://ffmpeg.org/ffmpeg-filters.html). O detector mede mudança visual; a classificação de cenas e suas funções depende de revisão do agente.
