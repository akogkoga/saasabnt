# Fontes de motion e 3D

- Para narrativa por scroll, presença de câmera e composição de seções, consulte [Scrolltide](https://www.scrolltide.co/). [MotionSites](https://motionsites.ai/) e [Jiro](https://jiro.build/) ajudam a explorar backgrounds, recortes e ritmos de entrada. Use a referência para identificar a mecânica e valide a autorização antes de empregar código ou ativos.
- Para transições de estado e microinterações, consulte [60fps](https://60fps.design/). Registre entrada, saída, interrupção e resposta a toque ou teclado.
- Para implementar 3D, comece com o [exemplo oficial de Three.js](https://threejs.org/examples/) mais próximo da mecânica. Siga a versão instalada e consulte a skill `threejs-director` quando disponível.
- Para GLSL, confira as entradas documentadas no [Shadertoy](https://www.shadertoy.com/howto) e a implementação permitida do efeito. Um shader com buffer anterior, canais externos ou entrada de mouse exige um mapeamento explícito desses recursos.

## Roteiro de transposição

| Etapa observada | Decisão de implementação | Teste |
| --- | --- | --- |
| Seções de referência do Scrolltide | Mapeie cada capítulo a conteúdo semântico. Use `position: sticky` ou scroll nativo quando atender a sequência. Separe progresso visual e navegação por âncora. | Barra de endereço móvel, âncora direta, fim do trecho fixo, scroll para trás com teclado e modo reduzido. |
| Background de MotionSites ou Jiro | Identifique plano de fundo, máscara e contraste. Reconstrua a mecânica em uma composição própria e mantenha texto e CTA como DOM. | Desktop e tela estreita, contraste do estado mais claro e fallbacks para vídeo, canvas ou fonte remota indisponível. |
| Microinteração de 60fps | Reproduza a sequência de intenção, feedback e estabilização sem depender de gesto exclusivo da tela original. | Pressão repetida, reversão e chegada ao estado final por teclado. |
| Cena Three.js | Use a proporção do contêiner. Dimensione o buffer apenas quando mudar e ajuste a matriz de projeção. Descarte geometrias, materiais, texturas e render targets conforme o ciclo de vida. | Redimensionamento, modo reduzido, perda de contexto e reentrada na rota. Use as guias de [responsividade](https://threejs.org/manual/pages/responsive.html) e [descarte](https://threejs.org/manual/pages/how-to-dispose-of-objects.html). |
| Shader procedural | Mapeie tempo, resolução em pixels do buffer, ponteiro e canais. Normalize a proporção, defina a origem e separe a imagem de saída de buffers de realimentação. Detecte suporte antes do render. | Quadro estável em dois tamanhos, bordas durante resize, cor no pipeline final e alternativa sem GPU. |

Em um shader original de fundo, use uma entrada de tempo explícita e defina um quadro estático para reduzir movimento. Se houver texturas remotas, carregue sob demanda e verifique o efeito sem elas. Para diagnosticar primeiro um único quadro, congele o tempo e meça apenas a saída depois de estabilizar a resolução.
