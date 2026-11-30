# Sanitização e migração de qualidade

Descubra os comandos reais de lint, tipos, testes e build; selecione os que
sustentam as alegações da tarefa. Registre resultado e contagens antes de editar.
Uma ferramenta ausente não significa zero erros.

## Sanitização

Liste código morto, marcadores TODO/FIXME e dependências possivelmente sem uso.
Confirme referências estáticas, importações dinâmicas, entrypoints, exports
públicos e requisitos de peers antes de remover. Mudanças mecânicas autorizadas
podem prosseguir; dúvidas sobre comportamento ou API precisam de resolução.
Não remova TODO que documenta uma lacuna ainda real. Trabalhe em unidades
revisáveis e compare evidências de antes e depois.

## Redução de avisos

Meça avisos por regra e arquivo usando saída completa ou JSON. Fixar avisos e
relaxar a configuração são resultados distintos: não relaxe uma regra para
simular uma correção. Use o escopo e a severidade escolhidos pelo usuário;
quando uma decisão cara ainda não estiver resolvida, apresente seu impacto.
Não suprima diagnósticos ou altere testes para esconder regressões.

## Arquivos grandes

Use o limite já configurado; 350 linhas é o padrão sugerido pelo toolkit quando
o usuário pedir sua adoção. Não transforme esse padrão em exigência global.
Ordene os arquivos pelos resultados atuais do lint. Procure separações naturais:
serviço de domínio, subcomponente, repositório de dados ou utilitário do domínio.
Preserve nomes e assinaturas de exports. Evite cortes por número de linha ou
módulos misc/utils sem responsabilidade clara. Se não houver separação natural,
registre isso em vez de fabricar uma abstração.

Valide cada extração com testes pertinentes e tipos quando existirem. Preserve
o histórico e as mudanças do usuário. Crie commits somente conforme o fluxo
solicitado. Finalize com resultados medidos e pendências por arquivo/regra.
