# VoiceStudio remoto

Documentação revisada no commit `4df5033e5a1a92e22936fb4d7d2d39e03cf10a91` de debpalash/VoiceStudio: docs/install/agent.md, docs/install/linux.md, docs/mcp.md e docs/agentic-voice.md. Consulte as versões atuais antes de instalar no servidor.

No computador mais potente, instale a versão Electron oficial ou um backend headless documentado. Antes de qualquer modelo, confirme tamanho, licença e suporte pt-BR. Use um engine explícito já instalado, voz própria/licenciada/consentida e verifique `/health`, `/openapi.json`, `/v1/models` e `/v1/audio/voices`.

Prefira túnel SSH para o notebook, sem abrir portas públicas:

```bash
ssh -N -L 3900:127.0.0.1:3900 usuario@servidor
```

Ou use HTTPS privado com autenticação. Nunca envie chave para HTTP remoto. Configure no backend `OMNIVOICE_API_KEY`, mantenha analytics/cloud opt-in e não marque consentimentos pelo usuário. Um proxy deve impor sua própria autenticação; HTTPS sozinho não autentica. Configure saída MCP no **backend**, não como env de MCP HTTP no cliente:

```bash
OMNIVOICE_MCP_OUTPUT_MODE=files
OMNIVOICE_MCP_BASE_PATH=/diretorio/privado/de/audio
```

O caminho remoto `output_path` não existe necessariamente no notebook. Baixe WAV por uma rota autenticada ou use o bridge, que grava os bytes locais de `/v1/audio/speech`.

Em `~/.config/codex-av-studio/config.json`, preencha `voicestudio.service_root`, `model` (engine instalado), `voice`, `voice_authorized=true` e `api_key_env=VOICESTUDIO_API_KEY`. Forneça a chave no ambiente; ela não é gravada no JSON. O bridge confere `/health` e o modelo anunciado, recusa redirects e só depois pede WAV. A API compatível é a do VoiceStudio, sem SDK ou cobrança OpenAI.

Depois de confirmar o servidor real, faça backup de `~/.codex/config.toml` e adicione apenas:

```toml
[mcp_servers.voicestudio]
url = "http://127.0.0.1:3900/mcp/"
http_headers = { "X-OmniVoice-Client-Id" = "codex-av-studio" }
bearer_token_env_var = "VOICESTUDIO_API_KEY"
startup_timeout_sec = 30
tool_timeout_sec = 180
```

Para HTTPS, substitua pelo endpoint privado autenticado, preservando `/mcp/`. Se usar o compartilhamento LAN nativo, siga a documentação do PIN; não exponha a porta na internet. Este exemplo não foi adicionado aos MCPs atuais porque não há backend VoiceStudio ativo. Após configurar, teste check_health/list_voices e uma voz autorizada sem habilitar clonagem ou baixar modelos por inferência.
