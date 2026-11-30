# Perfil de movimento

1. Capture o mesmo trecho, dados, viewport e configuração antes e depois. Compare início e fim da interação, recalc de estilo, layout, paint, composição e long tasks.
2. Se o trabalho é de layout, reduza escritas concorrentes e leituras repetidas. Se é paint ou GPU, reduza efeito de área inteira, DPR, camadas, texturas ou passes.
3. Suspenda loops fora da viewport e quando a aba estiver oculta. Cancele listeners e tarefas ao desmontar. Use tabela ou conteúdo DOM como fallback quando o canvas falhar.
4. Verifique toque, movimento reduzido, largura estreita e CPU limitada. Registre P95 de frame time quando reproduzível, recursos do teste e impacto no fluxo.

- [web.dev — High-performance CSS animations](https://web.dev/articles/animations-guide)
