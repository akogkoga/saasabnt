# Cenários de integração e teste

Use a linha correspondente depois de abrir a documentação técnica do efeito. A propriedade ou o estado do componente segue a referência vinculada no `SKILL.md`.

| Biblioteca ou modelo | Fonte real de estado | Teste e alternativa |
| --- | --- | --- |
| Border Beam | Envio, trabalho em curso, erro e finalização da ação ao redor do elemento | Simule operação rápida, longa, cancelada e repetida. Confira se o contorno encerra em todos os resultados. Um foco visível e o rótulo continuam independentes. |
| Thinking Orbs | Estado semântico do trabalho, como buscando, escrevendo ou aguardando | Teste toque duplo e resposta fora de ordem. Anuncie etapas relevantes pelo status textual, com uma versão estática para movimento reduzido. |
| Liquid Gooey | Abertura e fechamento de menus ou estado do carregamento | Teste dimensões estreitas, toque e foco. Garanta que controles separados ainda possam ser acionados quando as formas se sobrepõem. |
| Voice Glow | Nível de áudio de uma sessão de microfone iniciada pelo usuário | Estado inicial sem permissão, permissão negada, silêncio, entrada removida e parada. Desligue a captura ao sair e mostre indicação textual de gravação. |
| Voice Ring | Sessão de voz e nível de áudio, com fases da conversa | Teste silêncio, início, interrupção, falha e cancelamento. Confirme que o anel pode ser substituído pelo estado textual e por um controle de interrupção. |
| Distortion Waves | Uma transição real entre duas superfícies já renderizáveis | Teste ação repetida, retorno, clique durante a transição e WebGL indisponível. Renderize o estado de destino de imediato no modo reduzido. |
| Bot Avatars | Estado publicado pelo agente, separado da presença do widget | Teste agente ocupado, parado, desconectado e várias instâncias. Use avatar estático com nome e estado acessível quando houver pouca capacidade gráfica. |
| Metal FX | Estado de uma única área que merece realce, como um CTA ou um título | Compare instâncias, cores e tamanho. Teste perda de contexto ou GPU indisponível com texto e ação preservados pelo DOM. |
| Image FX | Estado do pedido e confirmação de que a mídia carregou | Teste erro, cancelamento, imagem muito larga e troca de pedido. Reserve a proporção para evitar deslocamento e preserve uma alternativa textual para a imagem final. |
| Magnetic UI | Leituras de sensor em um kit e dispositivo compatíveis | Teste conexão e perda do bridge ou do sensor. Mantenha atalhos por toque/teclado. Confirme o kit e a licença antes de distribuir o modelo. |
| Voice Position | Posição estimada com Microfone e kit iOS | Teste voz central, lateral, silêncio e permissão negada. Use um estado neutro ou manual se a estimativa estiver indisponível. |
| Mood Recognition | Sinal local probabilístico de interação | Teste sinais fracos e falsos positivos. Ofereça ajuda sem impedir o fluxo e mantenha ajuda acionável pela pessoa. Verifique o runtime e as condições da licença do modelo. |

Use estados determinísticos numa fixture para testar a integração visual sem enviar dados reais. Registre separadamente se foi executado o pacote, um modelo, um mock de entrada ou apenas a alternativa local. Testes com input simulado deixam permissão de microfone, sensores e precisão de modelos para uma etapa em dispositivo.
