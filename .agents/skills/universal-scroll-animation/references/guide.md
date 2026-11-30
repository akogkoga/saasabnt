# Padrões de movimento

| Padrão | Aplicação | Implementação e teste |
|---|---|---|
| CSS transitions / animations | Feedback local, entrada breve, mudança previsível | Transicione propriedade específica. Sob reduced motion, elimine deslocamento e mantenha a mudança de estado. |
| FLIP | Reordenar elementos com continuidade | Meça retângulos inicial e final em lotes. Inverta a diferença de posição e tamanho e anime o transform até a identidade. Teste interrupção e scroll. |
| Springs | Gesture release, drag, mudanças com continuidade de velocidade | Controle damping e stiffness no mesmo componente. Teste overshoot, repetição e alvos extremos. |
| Shared layout | Transição entre lista e detalhe | IDs estáveis e únicos. Motion layoutId ou View Transitions com fallback que atualiza o estado. Devolva o foco ao fechar. |
| Stagger | Revelação de um grupo curto | Limite o atraso total. Conteúdo e foco disponíveis antes do fim. |
| SVG morphing | Continuidade entre formas | Use paths compatíveis ou MorphSVG. Preserve viewBox, escala, nome e estado visual. |
| Scroll-driven CSS | Progresso simples ou reveal | Ative com suporte ao recurso e preferência de movimento. Fallback visível. |
| ScrollTrigger | Scroll narrativo com scrub, pin e timelines | Aplique ao conteúdo decorativo, recalcule medidas após mudanças de layout e destrua triggers ao desmontar. |
| Parallax | Profundidade de camada | Use amplitude moderada, sem afetar leitura. Remova sob movimento reduzido e considere pausa fora da viewport. |
| Tipografia cinética | Hierarquia e ritmo de leitura | Use uma cópia semântica e marque duplicatas visuais como decorativas. Preserve leitura e tempo de exposição. |
| Procedural | Simulação visual ou variação repetível | Use seed e delta temporal. Em vídeo, derive do frame. Em tempo real, pause quando invisível. |
| Partículas e GPU | Volume de elementos ou efeitos de pixel | Use pooling ou instancing. Teste preenchimento e memória. Transform na UI pode compor na GPU conforme navegador e camada. |

```css
.card { transition: transform 160ms ease-out; }
@media (hover: hover) { .card:hover { transform: translateY(-2px); } }
@media (prefers-reduced-motion: reduce) {
  .card { transition: none; }
  .card:hover { transform: none; }
}
```

- [Motion](https://motion.dev/docs)
- [GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- [MDN View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
- [MDN CSS scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations)
