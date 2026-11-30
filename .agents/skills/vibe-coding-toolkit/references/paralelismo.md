# Ondas de subagentes

Aplique quando a orquestração tiver sido solicitada e ferramentas de subagentes
estiverem disponíveis. Em ambiente sem esse suporte, execute sequencialmente.

Cada tarefa recebe identificador, objetivo, arquivos exatos ou globs,
dependências e critério de verificação. Escopo incerto exige investigação ou
execução sequencial, não uma suposição de independência.

Na mesma onda, tarefas não podem depender uma da outra, inclusive transitivamente,
nem editar arquivos compartilhados. Inclua lockfiles, registries, testes comuns
e logs no cálculo do escopo. O coordenador é responsável pelos registros comuns
após a onda; implementadores reportam arquivos tocados e verificações reais.

Em workspace compartilhado, implementadores não criam commits concorrentes.
Se commits fizerem parte do pedido, o coordenador os cria sequencialmente com o
HEAD atual. Uma colisão inevitável pode justificar worktrees separados; inclua
a integração e resolução de conflitos no plano. Revisões de leitura podem ser
paralelas, com achados depois deduplicados.

Os nomes backend/frontend/test-engineer descrevem papéis, não agentes
pré-instalados. Não use configurações de agentes ou hooks do Claude como se
fossem mecanismos do Codex.
