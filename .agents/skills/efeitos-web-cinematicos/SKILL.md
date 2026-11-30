---
name: efeitos-web-cinematicos
description: Traduza referências de Scrolltide, MotionSites, Jiro, 60fps, Three.js ou Shadertoy em efeitos web originais com movimento, rolagem, 3D ou shaders. Use quando a interação ou a cena faz parte do briefing.
---

# Efeitos web cinematográficos

Observe a referência e descreva o resultado desejado em termos verificáveis. Registre o gatilho, o elemento que se move, a propriedade, como o efeito termina e o estado de quem pula a animação. Consulte [fontes de motion e 3D](references/fontes.md) para localizar exemplos e documentação.

Escolha a tecnologia a partir do comportamento e da stack do projeto. CSS ou View Transitions podem atender animações de estado simples. Aproveite Motion ou GSAP quando o projeto já usa a biblioteca e precisa de sequência ou interrupção. Use Three.js quando há câmera, geometria, iluminação ou composição 3D. Prefira reaproveitar um canvas existente quando a cena faz parte da mesma experiência.

Em efeitos dirigidos por scroll, mantenha conteúdo e navegação disponíveis com rolagem nativa. Dimensione a cena a partir do contêiner. Limite o custo do canvas em dispositivos de menor capacidade e pare o trabalho contínuo quando a cena estiver fora de vista. Libere texturas, geometria, ouvintes e callbacks ao desmontar. Siga a intensidade de movimento definida pelo projeto e preserve leitura e ação em `prefers-reduced-motion`.

Ao portar um shader, confira a licença do exemplo e mapeie as entradas necessárias (resolução, tempo, ponteiro e texturas). Verifique origem de coordenadas, lado do eixo Y, proporção, espaço de cor e disponibilidade de multipass. Teste primeiro um quadro em resolução fixa e depois redimensionamento e animação. Use uma alternativa estática se o renderizador falhar.

Cheque a rota em desktop e mobile com teclado, toque e movimento reduzido. Se o efeito usa GPU, confirme a aparência e o custo na cena integrada, incluindo navegação para fora e de volta.
