---
name: universal-design-systems
description: "Projeta e evolui tokens, primitives e componentes de um design system. Ative para governança, tematização, APIs de componentes ou migrações."
---
# universal-design-systems

## Ativação e objetivo

Projeta e evolui tokens, primitives e componentes de um design system. Ative para governança, tematização, APIs de componentes ou migrações. Estabilize papéis semânticos, comportamento e opções públicas.

## Workflow e boas práticas

1. Invente apenas tokens que correspondam a variações em uso. Modele primitive, token semântico e alias local quando necessário.
2. Documente variantes, anatomia, estados e decisões responsivas. Preserve chamadas existentes durante migrações e teste temas em uso.
3. Faça inventário de duplicatas pelo papel e pelo comportamento. Coordene depreciações com substitutos e verifique efeitos no consumidor.

## Antipadrões

Evite tokens de cor com nomes contextuais no nível primitivo, booleanos combináveis sem contrato e componentes gigantes com todos os casos.

## Exemplo técnico

Mapeie `--action-bg` à cor de marca no tema padrão e a uma cor ajustada por contraste no tema escuro.

## Aceitação e checklist

- [ ] Temas e estados apresentam contraste, as variantes têm exemplos e chamadas antigas seguem o contrato durante migração.
- [ ] Registre o cenário executado e a evidência de aceite.

## Compatibilidade e dependências opcionais

Use o fluxo com as ferramentas autorizadas do agente. O núcleo é independente de provedor. Recursos opcionais incluem CSS custom properties e a infraestrutura de documentação existente.

Consulte [o guia complementar](references/guide.md) para aprofundar esta etapa quando a biblioteca local estiver acessível.
