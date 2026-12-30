# Plano de execução — Tech Challenge Fase 2

Responsável: Matheus, com apoio do assistente na implementação, análise e revisão. Preparado em 30/12/2026 a partir do enunciado completo, de 14 páginas.

## Compromissos e capacidade

- Prazo oficial informado por Matheus: **terça-feira, 19/01/2027, às 23:59**. Horário confirmado por Matheus em 30/12/2026; conferir o fuso de referência e eventual exigência institucional de registrar o link em T01.
- Entrega centralizada em repositório **público no GitHub**, conforme decisão de Matheus. README como ponto de entrada e release pública `v1.0.0` como versão final de entrega, com links acessíveis sem login.
- Envio previsto: **17/01/2027**. Reserva para correções: **18 e 19/01**.
- Disponibilidade confirmada: **3–4 horas por dia**. Planejamento: **60 horas**, sem contar a preparação deste plano ou diferenciais opcionais.
- Descanso previsto: **31/12 e 01/01**. Datas e horas seguem America/Manaus. Timestamps técnicos serão armazenados em UTC.
- Desenvolvimento e validação técnica concluídos até **14/01**; documentação e vídeo entre **15 e 17/01**.
- Trabalho individual, uma tarefa principal por vez. Documentação, métricas e evidências acompanham cada etapa.

Este é um plano de execução, não uma promessa de nota ou orçamento financeiro. O recorte dos dados depende do inventário da fonte. Custos e limites monetários serão definidos antes de executar cargas; não foram provisionados recursos nesta preparação.

## Resultado esperado

Uma pipeline híbrida executada de verdade no GCP, com ingestão batch e eventos simulados, camadas Bronze/Silver/Gold, seis entidades usadas analiticamente, qualidade bloqueante, observabilidade persistida, alerta demonstrado e custos medidos. A entrega inclui repositório reproduzível, base Gold preservada para a Fase 3, README completo, evidências e vídeo executivo de até cinco minutos.

### Escopo obrigatório

| Entrega | Conteúdo mínimo | Evidência de conclusão |
|---|---|---|
| Fonte e batch | Seis entidades oficiais e dicionário; forma de acesso justificada | Manifesto, consultas/scripts, contagens e execução cloud |
| Bronze | Fonte preservada, metadados de ingestão e histórico entre execuções | Duas execuções com snapshots anteriores consultáveis |
| Silver | Tipos, chaves, categorias, nulos e integrações validados | Tabelas tratadas e relatórios de qualidade |
| Gold | Resultado municipal/UF, comparação com metas e evolução temporal | Consultas com resultados rastreáveis e linhagem das seis entidades |
| Streaming | Mensageria, processamento incremental e tratamento de inválidos/duplicados | Eventos válidos chegam à análise; inválidos e duplicados não distorcem resultados |
| Qualidade | Regras bloqueantes/informativas, match rate de cada join, persistência | Falha provocada impede publicação e retorna status de erro |
| Observabilidade | Duração, volume, status, latência e notificação | Histórico de execuções e alerta de falha recebido no canal escolhido |
| FinOps | Armazenamento/consultas/compute medidos e projeção mensal | Tabela de unidades, quantidades, tarifas, cadência e custos |
| Cloud e reprodução | Execução real, configuração externa e dependências fixadas | IDs de jobs, contagens e execução a partir de clone limpo |
| Aplicação em IA | Gold exportada, esquema e orientação de uso sem vazamento de alvo | Snapshot versionado e documentação para a Fase 3 |
| Comunicação | README, diagrama fiel, limitações e vídeo de até 5 minutos | Repositório e release GitHub acessíveis, duração conferida e versão final registrada |

Dashboard não é obrigatório. Treinar modelo pertence à próxima fase. Não são planejados Kubernetes, cluster Spark/Kafka, múltiplas nuvens ou aplicação web. Essa delimitação protege as horas disponíveis.

### Pontuação do enunciado

| Critério | Pontos | Tarefas principais |
|---|---:|---|
| Ingestão híbrida | 15 | T03–T08, T15–T18 |
| Arquitetura Medalhão | 15 | T08–T14, T17, T25 |
| Qualidade | 10 | T09–T12, T18, T23–T24 |
| Monitoramento e observabilidade | 10 | T19–T20, T24 |
| FinOps | 10 | T05–T06, T21–T22 |
| Cloud e organização do repositório | 10 | T02, T06, T24, T27–T28 |
| README e documentação | 5 | T26, T29–T30 |
| Vídeo executivo | 15 | T31–T33 |
| **Total** | **90** | |

Referência: PDF, páginas 12–13. A apresentação tem o mesmo peso individual de ingestão híbrida e Medalhão; reservar seu tempo é parte do projeto técnico.

## Arquitetura de referência

**Nuvem escolhida para o plano: GCP.** A fonte já é oferecida no BigQuery pelo enunciado. Concentrar execução, armazenamento e mensageria nessa nuvem reduz integrações entre provedores. A escolha do acesso nativo ou de arquivos será fechada em T05 após medir volume, disponibilidade e localização da fonte em T03.

Matheus forneceu o link de `basedosdados.br_inep_avaliacao_alfabetizacao.uf`, com `feisty-reef-515514-g2` selecionado como projeto no console. Fonte e contexto de execução são identificadores distintos. Ver [registro da fonte](../docs/FONTE_DADOS.md); permissões, billing, localização e esquemas ainda serão verificados.

| Função | Desenho planejado | Decisão a verificar na execução |
|---|---|---|
| Fonte oficial | Base dos Dados, dataset `br_inep_avaliacao_alfabetizacao` | Projeto público, permissões, localização, anos e esquemas reais |
| Batch | Job em Cloud Run com consultas SQL/cliente BigQuery | Memória, duração, autenticação e limite de bytes por consulta |
| Bronze | Snapshots imutáveis em Cloud Storage | Prefixos por entidade/data/run_id; formato fiel ao acesso escolhido |
| Silver/Gold | Datasets separados no BigQuery | Tabelas intermediárias validadas antes de publicar a próxima camada |
| Eventos | Simulador → Pub/Sub → serviço autenticado em Cloud Run | Contrato, entrega repetida, quarentena e checkpoint |
| Bronze de eventos | Payload original persistido antes de confirmar recebimento | Repetição/reprocessamento seguros mesmo em falha parcial |
| Atualização analítica | Processamento incremental por chave/event_id, em micro-lotes curtos | Cadência pequena de demonstração, sem atualizar uma tabela inteira por evento |
| Operação | Logs estruturados e tabela append-only de execuções/regras | run_id, duração, contagens, status, falhas e rastreio por etapa |
| Alertas | Cloud Monitoring e canal de notificação de Matheus | Disparar falha controlada e medir tempo de recebimento |
| Apoio ao deploy | Artifact Registry e Cloud Build quando necessários | Incluir armazenamento de imagens e builds na apuração de custo |

SQL fará as transformações principais; o código de apoio será pequeno. T02 foi concluída em 30/12/2026: `.venv` isolada com Python 3.13.7, Git 2.56.1.windows.2 e Google Cloud CLI 596.0.2 verificados, pasta local conectada ao histórico `main`, dependências fixadas e configuração de exemplo preparada. Matheus concluiu o login Google; T03 aguarda confirmação do projeto e permissão `serviceusage.services.use` após a primeira tentativa ter sido recusada pela API. Ver [ambiente](../docs/AMBIENTE.md), [evidência local](../evidencias/ambiente_local.json) e [tentativa de inventário](../evidencias/inventario_fonte.json).

```mermaid
flowchart TD
    F[Base dos Dados: seis entidades e dicionário] --> B[Batch em Cloud Run]
    B --> BR[Bronze: snapshots no Cloud Storage]
    BR --> QS[Validações de entrada]
    QS --> S[Silver no BigQuery]
    S --> QG[Validações de integração e joins]
    QG --> G[Gold oficial no BigQuery]
    P[Simulador identificado como simulado] --> M[Pub/Sub]
    M --> C[Consumidor em Cloud Run]
    C --> E[Bronze de eventos e quarentena]
    E --> I[Validação e processamento incremental]
    I --> SG[Silver e Gold de simulação separadas]
    G --> X[Exportação versionada para Fase 3]
    B -.-> O[Histórico de métricas e alertas]
    C -.-> O
    QG -.-> O
```

O diagrama representa uma proposta. Atualizá-lo em T28 para refletir exclusivamente os componentes executados. Não afirmar implantação, agendamento ou alertas em funcionamento antes das evidências.

Para conter o escopo, o streaming pode atuar sobre uma entidade de indicadores. As seis entidades precisam participar da pipeline como um todo, sem exigir streaming em todas elas. A Gold de simulação ficará separada da Gold oficial; qualquer visão conjunta deverá preservar `origem_dado` e exigir seleção explícita de cenário.

Referências técnicas consultadas em 30/12/2026: [integração Pub/Sub e Cloud Run](https://docs.cloud.google.com/run/docs/tutorials/pubsub), [comportamento de assinaturas push](https://docs.cloud.google.com/pubsub/docs/push) e [estimativa e controle de custos no BigQuery](https://docs.cloud.google.com/bigquery/docs/best-practices-costs). São referências para implementação; não substituem medir o próprio ambiente.

## Calendário diário

As horas são esforço total do dia, sem sobreposição de pessoas. A coluna de saída define o que precisamos poder mostrar ao terminar.

| Data | Horas | Tarefas | Saída verificável |
|---|---:|---|---|
| 30/12/2026 | 2 | T01–T02 | Escopo validado, prazo conferido e ambiente/repositório preparados |
| 31/12/2026 | 0 | Descanso | Sem atividade obrigatória |
| 01/01/2027 | 0 | Descanso | Sem atividade obrigatória |
| 02/01 | 4 | T03–T04 | Inventário das sete tabelas e contrato de chaves/recortes |
| 03/01 | 4 | T05–T06 | Acesso escolhido e primeira execução real no GCP |
| 04/01 | 4 | T07–T08 | Batch completo e histórico Bronze comprovado |
| 05/01 | 4 | T09–T10 | Silver padronizada e regras de população/ponderação documentadas |
| 06/01 | 4 | T11–T12 | Joins medidos e qualidade bloqueante demonstrada |
| 07/01 | 4 | T13–T14 | Gold oficial com uso analítico das seis entidades |
| 08/01 | 4 | T15–T16 | Eventos publicados, recebidos e preservados na Bronze |
| 09/01 | 4 | T17–T18 | Streaming até a Gold com deduplicação, quarentena e latência |
| 10/01 | 4 | T19–T20 | Histórico operacional e alerta de falha demonstrado |
| 11/01 | 4 | T21–T22 | Consumo medido e estimativa mensal documentada |
| 12/01 | 4 | T23–T24 | Testes essenciais e demonstração integrada em nuvem |
| 13/01 | 3 | T25–T26 | Snapshot Gold da Fase 3 e limitações/aplicação em IA |
| 14/01 | 3 | T27–T28 | Clone limpo executado e evidências finais de cloud |
| 15/01 | 3 | T29–T30 | README completo e auditoria de evidências |
| 16/01 | 3 | T31–T32 | Vídeo de até 5 minutos acessível pelo README |
| 17/01 | 2 | T33–T34 | Revisão final e publicação da release GitHub de entrega |
| 18/01 | Reserva | T35 | Corrigir eventual bloqueio ou problema de acesso |
| 19/01 | Reserva | T36 | Prazo oficial às 23:59; confirmar acesso à release e registro do link, se exigido |
| **Total planejado** | **60** | | **Reserva não incluída nas 60 horas** |

Se começarmos depois de 30/12, redistribuir as duas horas iniciais sem consumir silenciosamente a reserva. Qualquer atraso superior a um dia exige revisar a fila ao fim da sessão.

## Marcos e dependências

| Marco | Data | Condição para passar |
|---|---|---|
| M1 — acesso e cloud | 03/01 | Leitura real da fonte e job real com evidência |
| M2 — batch analítico | 07/01 | Seis entidades → Bronze → Silver → Gold, com qualidade |
| M3 — streaming completo | 09/01 | Mensagem → Bronze → Silver/Gold; teste de duplicado e inválido |
| M4 — operação demonstrável | 12/01 | Falha bloqueada, alerta recebido, métricas e custo medidos |
| M5 — congelamento técnico | 14/01 | Reprodução em clone limpo e snapshot para próxima fase |
| M6 — entrega publicada | 17/01 | README, evidências, vídeo e release GitHub com tag e commit identificados |

Caminho principal: T01/T02 → T03/T04 → T05/T06 → T07/T08 → T09/T10 → T11/T12 → T13/T14 → T15–T18 → T19–T24 → T25–T30 → T31–T34. As dependências específicas estão no CSV. Preparar o esqueleto do README e capturar evidências desde o início reduz retrabalho, sem duplicar as horas de revisão final.

## Contratos de dados e uso das entidades

Os nomes abaixo são os do enunciado. A existência e grafia das colunas de negócio, as chaves, os anos e a cobertura serão conferidos em T03; não inventar campos da fonte.

| Entidade | Uso analítico previsto |
|---|---|
| `municipio` | Resultado oficial no grão municipal e evolução temporal |
| `uf` | Resultado oficial estadual e referência contextual para municípios |
| `meta_alfabetizacao_municipio` | Gap e situação frente à meta municipal compatível |
| `meta_alfabetizacao_uf` | Gap e trajetória estadual |
| `meta_alfabetizacao_brasil` | Referência nacional pactuada, identificada como meta |
| `alunos` | Agregados de avaliados, pesos e cobertura; perfil de microdados na análise municipal/UF |
| `dicionario` | Tradução oficial de rede, série, presença e demais categorias |

Gold planejada: `gold_municipio_ano`, `gold_uf_ano`, `gold_trajetoria_metas` e `gold_eventos_simulados`. Nomes de saída são propostas do projeto. Preservar rede e série nas chaves quando existirem; tabelas rotuladas por ano não podem colapsar silenciosamente esses recortes. Não criar um indicador nacional observado por média simples de municípios. Se não existir agregado oficial nacional na fonte, documentar sua ausência e apresentar a meta nacional como referência, sem inventar resultado oficial.

Regras indispensáveis para implementação e revisão:

1. Usar as seis entidades em saídas ou análises; carregar e abandonar uma tabela não atende ao PDF (p. 5).
2. Conferir códigos/tipos nos dois lados dos joins. Medir **correspondência e multiplicação de linhas** após cada join. Definir limiar justificado por cobertura; não escolher um percentual apenas para aprovar a carga (p. 7).
3. Preservar o dado bruto em cada execução: criar nova data/run_id e não sobrescrever o diretório completo (p. 6).
4. Evitar preenchimento genérico de nulos com zero. Meta ausente recebe `sem_meta`, distinta de `atingiu` e `nao_atingiu` (pp. 11–12).
5. Mapear categorias pelo dicionário; código desconhecido recebe categoria explícita e verificação de contagem zero antes da publicação (pp. 4 e 12).
6. Agregados de alunos usam presença/avaliação e peso amostral segundo o dicionário. Denominador considera avaliados, não todos os registros. Não comparar recortes diferentes de rede/série (p. 12).
7. Usar meta pactuada da tabela. O PDF destaca valor 80 para rede Pública na coluna de 2030; verificar na fonte e manter universalização como cenário aspiracional identificado (pp. 2–3).
8. Bronze de eventos preserva payload; Silver/Gold deduplicam por chave do evento. Confirmar recebimento somente depois da persistência durável, prevendo reentrega e falha parcial (pp. 5–6).
9. Simulador grava `produced_at`; consumidor registra `ingested_at` ao receber. Medir separadamente latência de ingestão e tempo até publicação analítica, sem reutilizar o mesmo relógio lógico para simular zero (p. 8).
10. Regra bloqueante falhou: persistir relatório, interromper, manter a última publicação válida e retornar erro. `except` genérico não pode converter falha em sucesso (p. 7).
11. Snapshot oficial para Fase 3 exclui eventos simulados e descreve disponibilidade temporal de atributos. Variáveis derivadas do alvo não viram features (pp. 7 e 10).

## Qualidade e testes que precisamos demonstrar

| Cenário | Comportamento e evidência esperados |
|---|---|
| Fluxo válido | Publica Gold, com contagens e resultados rastreáveis |
| Chave essencial ausente | Reprova regra bloqueante antes da próxima publicação |
| Código inexistente no dicionário | Detecta desconhecido e impede classificação como categoria válida |
| Join com chaves incompatíveis | Match rate fica abaixo do limiar e bloqueia; anti-join mostra não correspondidos |
| Join muitos-para-muitos acidental | Detecta multiplicação indevida em relação ao grão declarado |
| Duas cargas da mesma fonte | Bronze mantém os dois snapshots; Silver/Gold não duplicam fatos |
| Meta ausente | Mantém valor nulo e estado `sem_meta` |
| Evento duplicado | Preserva rastreio da reentrega e aplica efeito analítico uma única vez |
| Evento inválido | Quarentena persistida e motivo; não altera Gold válida |
| Evento atrasado/fora de ordem | Aplica regra definida, sem sobrescrever atualização mais recente indevidamente |
| Falha parcial e retentativa | Reprocessa sem perda e sem efeito duplicado na análise |
| Falha de execução em cloud | Status final de erro, relatório preservado e alerta recebido |

Usar pequenos dados controlados nos testes de transformação e pelo menos uma demonstração integrada no GCP. Não limitar evidências a execução local, dry run ou plano de infraestrutura. Fixtures de falha ficam separadas dos dados oficiais.

## FinOps, métricas e operação

Definir em T05 o orçamento tolerado por Matheus, região/localização compatível, recorte inicial e cadência de produção usada na projeção. Em T06 configurar alertas de orçamento e limites técnicos de consulta/compute; alerta de orçamento não é teto automático de gasto. O valor monetário ainda está pendente e será registrado antes de provisionar.

Em T21 coletar: bytes processados e faturados, IDs de jobs, tamanho dos objetos/tabelas, tempo/memória de compute, volume de mensagens, builds/imagens, logs e tráfego quando aplicáveis. Em T22 consultar tarifas oficiais da região e registrar data, moeda e fonte. Diferenciar custo efetivo do experimento, créditos/free tier e projeção de produção. Não inserir números fictícios para preencher o requisito.

Modelo da tabela final: serviço | unidade | quantidade medida por execução/armazenamento | cadência | quantidade mensal projetada | preço unitário e fonte/data | custo mensal projetado. Comparar pelo menos uma consulta antes/depois da otimização, medindo a diferença.

Métricas mínimas por execução/etapa: `run_id`, `stage`, início/fim, duração, linhas de entrada/saída/rejeitadas, bytes quando disponíveis, status e erro. Regras registram nome, severidade, valor medido e limite. Histórico é acumulativo. Matheus recebe notificações no canal configurado; medir o atraso real do alerta e registrar qual tempo de detecção foi demonstrado.

## Organização de trabalho

O CSV contém 36 itens, dos quais T01–T34 somam 60 horas e T35–T36 são reserva/prazo. Colunas: identificador, etapa, tarefa, prioridade, datas, esforço, dependências, status, responsável e critério de conclusão. Separador `;`, codificação UTF-8.

Estados: `A fazer`, `Em andamento`, `Bloqueada`, `Concluída`. Usar no máximo uma tarefa `Em andamento`. Não marcar concluída sem evidência do critério de aceite. Nas linhas de reserva, esforço zero significa ausência de alocação antecipada, não que correções levarão zero horas.

Ritual de cada sessão, incluído no esforço diário:

1. Abrir `STATUS.md`, escolher a próxima tarefa liberada e marcar início no CSV.
2. Implementar uma entrega pequena; o assistente ajuda com código, SQL, leitura de erros e revisão.
3. Executar a verificação relevante e guardar contagens/logs/IDs em `evidencias/` quando essa pasta existir.
4. Atualizar status, pendências e próxima ação; fazer commit quando o repositório de execução estiver criado.

Matheus realiza login, habilita billing conforme o limite definido, configura seu canal de alerta, grava/publica o vídeo e conclui o envio acadêmico. O apoio do assistente depende dos acessos e ferramentas disponíveis; essas ações pessoais estão previstas dentro das tarefas, não presumidas como já feitas.

### Entrega pelo GitHub

Decisão registrada em 30/12/2026: todos os materiais de entrega serão encontrados a partir do repositório GitHub da Fase 2. A execução técnica da pipeline permanece no GCP, conforme o requisito de execução real em nuvem do PDF.

- Repositório **público criado em 30/12/2026**: [matheuslima-code/tech-challenge-fase2-alfabetizacao](https://github.com/matheuslima-code/tech-challenge-fase2-alfabetizacao), branch `main`. Os avaliadores acessarão o repositório por link público, sem login ou convite. A preparação local T02 e o login Google foram concluídos; T03 aguarda definição do projeto de trabalho e ajuste de permissão de consumo/quota.
- Versionar código, SQL, dependências, configuração de exemplo, plano, decisões, custos, roteiro e evidências pequenas. O README será o índice com instruções de reprodução e links para cada critério de avaliação.
- Em T25, preservar a Gold oficial também como artefato de entrega da release, com esquema, contagem, checksum e instrução de obtenção; manter a cópia de trabalho no GCP para a Fase 3. Dimensionar os arquivos antes de publicar.
- Em T32, anexar o vídeo executivo ao pacote de release e inserir no README um link direto, testado, para o arquivo. A release pode permanecer em rascunho durante a preparação; o teste final de acesso ocorre após a publicação.
- Em T34, publicar a release `v1.0.0` vinculada à tag e ao commit final. As notas devem listar entregáveis, como reproduzir, evidências, limitações e artefatos. Guardar URL da release, SHA do commit e data de publicação.
- Em T33–T36, testar o link público do repositório, o README, a release, o vídeo e a Gold em janela anônima, sem login. Se a instituição exigir registrar a URL em um portal, cumprir essa formalidade com o link público da entrega GitHub.

Arquivos de vídeo e dados maiores serão anexos da release; o histórico Git recebe código, documentação e arquivos pequenos. Não versionar credenciais nem dumps volumosos da Bronze/Silver. Os artefatos da release devem respeitar os limites vigentes do GitHub, conferidos antes do upload. Referência: [documentação oficial de releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), consultada em 30/12/2026.

Estrutura inicial preparada em T02, a preencher durante a implementação sem misturar a Fase 1:

```text
2.tech-challenge-fase2-alfabetizacao/
  README.md
  planejamento/       # plano, tarefas e status já preparados
  src/               # batch, eventos e apoio às validações
  sql/bronze/        # definições de leitura/controle da camada bruta
  sql/silver/        # transformações e padronização
  sql/gold/          # produtos analíticos
  tests/             # cenários essenciais de qualidade e eventos
  docs/              # contratos, decisões, custos, operação e roteiro
  evidencias/        # execuções válidas e falhas controladas
  scripts/           # execução e deploy reproduzíveis
  .env.example       # somente nomes e valores de exemplo
```

Objetos/tabelas Bronze/Silver/Gold existirão na nuvem; as pastas de SQL não substituem materializar as camadas. Não versionar credenciais nem volumes de microdados no Git. Preservar a base Gold no storage, disponibilizar seu snapshot de entrega na release GitHub e documentar localização/versionamento e forma de obtenção pelo avaliador.

## Gestão de risco e redução de escopo

| Risco ou gatilho | Resposta planejada |
|---|---|
| Fonte/permissão bloqueada em 02/01 | Conferir credenciais, projeto público e alternativa de download aceita pelo PDF; documentar a troca |
| Billing/deploy não resolvido em 03/01 | Priorizar o smoke test de cloud; seguir com código local enquanto resolve a conta, mantendo a execução real como requisito |
| Microdados muito grandes para a primeira carga | Medir volume e adotar recorte determinístico por ano/UF/série/rede, compatível entre entidades; justificar cobertura e manter configuração expansível |
| Anos/coberturas incompatíveis | Fazer interseção explícita para comparação e mostrar ausências, sem preencher com zero ou fabricar correspondência |
| Streaming atrasado em 09/01 | Reduzir volume e entidades do simulador; manter mensageria, incremento, origem, deduplicação e quarentena |
| Atraso até 12/01 | Eliminar todos os opcionais e reduzir acabamento visual; preservar observabilidade, FinOps, vídeo e clone limpo |
| Divergência entre dado oficial e cálculo | Verificar universo, pesos, chaves e denominador; registrar limite/anomalia, sem forçar igualdade |
| Repositório, release ou vídeo sem acesso | Testar todos os links em janela anônima sem login; usar 18–19/01 para correção e guardar URL pública, tag e SHA finais |

Diferenciais, somente depois de todos os obrigatórios comprovados e sem consumir a reserva final: validação cruzada completa entre microdados e indicador oficial (estimativa adicional: 3 h), agendamento/retentativas com orquestração gerenciada (2 h) e infraestrutura como código (3 h). Testes essenciais e registro de anomalias já estão no escopo base. Não apresentar os diferenciais como implementados antes de executá-los.

## Revisão e vídeo

Roteiro sugerido, com alvo de 4min30s para caber no limite de 5 minutos:

| Tempo | Conteúdo |
|---|---|
| 00:00–00:35 | Problema de alfabetização e decisão pública que os dados apoiam |
| 00:35–01:30 | Fluxo batch/streaming e camadas do desenho realmente implementado |
| 01:30–02:35 | Produto Gold e um resultado educacional rastreável |
| 02:35–03:40 | Qualidade, falha bloqueada, observabilidade e custo medido |
| 03:40–04:30 | Uso futuro em IA, limites dos dados e conclusão executiva |

Checklist de entrega:

- [ ] As seis entidades têm uso analítico comprovado e o dicionário está aplicado.
- [ ] Batch e streaming executaram em cloud; a evidência mostra IDs, contagens e fluxo até Gold.
- [ ] Bronze mantém histórico após duas execuções.
- [ ] Todas as junções têm match rate, limiar e verificação de cardinalidade.
- [ ] Falha bloqueante foi provocada e a última Gold válida permaneceu disponível.
- [ ] Métricas/regras sobrevivem ao fim da execução e há alerta de falha demonstrado.
- [ ] Eventos simulados estão identificados e separados da base oficial.
- [ ] Custos incluem quantidades medidas, tarifas identificadas e cadência mensal.
- [ ] Snapshot Gold e orientação para Fase 3 foram preservados sem vazamento de alvo e disponibilizados na release de entrega.
- [ ] Clone limpo executa seguindo o README, com configurações externas e sem segredos.
- [ ] Diagrama e README descrevem apenas a implementação comprovada; limitações explícitas.
- [ ] Vídeo tem até 5 minutos e números coerentes com gráficos e repositório.
- [ ] Links públicos do repositório GitHub, evidências, vídeo e Gold funcionam em janela anônima sem login.
- [ ] Release pública `v1.0.0` publicada, com artefatos acessíveis, tag e SHA final registrados.
- [x] Prazo de 19/01/2027 às 23:59 informado por Matheus.
- [ ] Fuso de referência e eventual registro institucional do link foram conferidos e o comprovante, quando exigido, foi guardado.

Situação em 30/12/2026: T02 e login Google concluídos; T01 tem a conferência administrativa do fuso e eventual registro institucional do link ainda pendente. Próximo passo técnico: confirmar o projeto de execução e resolver a permissão de consumo/quota para liberar T03, sem implementar transformações antes de conhecer os esquemas reais.
