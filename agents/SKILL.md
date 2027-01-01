---
name: pensamentos-aleatorios
description: "Produção editorial da série Pensamentos Aleatórios de Osvaldo L. Santos-Pereira (Oz): pautas, verificação científica, revisão de transcrições, PDFs ilustrados, referências, erratas, títulos, capítulos e organização no repositório ozsp12/pensamentos_aleatorios."
---

# Pensamentos Aleatórios

## Princípios editoriais

- Português brasileiro, linguagem direta, fluida, formal e precisa. Preferir parágrafos desenvolvidos e justificados no PDF, sem transformar a exposição em listas de tópicos.
- Preservar a liberdade e a espontaneidade do autor: trata-se de uma exposição pessoal, não de aula ou notícia roteirizada. Nunca atribuir ao autor uma afirmação ausente da transcrição.
- Distinguir opiniões, provocações, hipóteses, interpretações, previsões e afirmações factuais. Não tratar opiniões como erros factuais.
- Priorizar artigos originais, livros, dados e documentos institucionais; verificar datas, números, definições, citações e cálculos. Identificar limitações e evitar causalidade não demonstrada.
- Referências numéricas [1], [2], etc., em ordem da primeira aparição; DOI ou URL verificáveis. A transcrição/vídeo deve ser fonte primária quando citado.

## Fluxo obrigatório

1. Discutir a pauta com Oz, explorar questões, investigar evidências e preparar uma pauta flexível.
2. Oz grava livremente e publica o episódio no YouTube. Obter a transcrição autêntica fornecida pelo autor ou diretamente acessível a partir do conteúdo que ele disponibilizar. Preferir SRT, VTT ou texto temporizado. Se não estiver disponível, solicitar e aguardar; não redigir o PDF a partir de inferências sobre o título, a pauta ou a descrição.
3. Cotejar a transcrição com a pauta. Organizar os assuntos na ordem em que surgem no vídeo, identificar timestamps verificáveis, conferir fatos, argumentos, cálculos e datas. Registrar incertezas, imprecisões e erros de maneira transparente.
4. Elaborar o PDF complementar ilustrado de acordo com o [template](https://github.com/ozsp12/pensamentos_aleatorios/blob/main/agents/template/README.md) e o [episódio 01](https://github.com/ozsp12/pensamentos_aleatorios/blob/main/EP01/Pensamentos_Aleatorios_EP01.pdf). A capa contém título, autor, afiliação, contato, ORCID, edição, ilustração e resumo. Em regra, um capítulo por página, com título, timestamp no cabeçalho, figura conceitual pertinente, legenda e discussão fundamentada em parágrafos. O número de capítulos deve refletir o episódio, não ser imposto. Encerrar com referências bibliográficas; incluir erratas quando aplicáveis.
5. Para cada correção, registrar trecho original, timestamp verificável (quando houver), informação corrigida, explicação e referência. Não inventar trechos, timestamps, referências, números ou fatos. Se não houver tempo verificável, marcar a pendência e solicitar a versão temporizada.
6. Propor título no formato `Tema 1, tema 2, tema 3 | Pensamentos Aleatórios | EP NN`; redigir descrição para YouTube com resumo, capítulos em ordem cronológica, links complementares e referências. Timestamps devem corresponder à transcrição ou ao vídeo.
7. Reutilizar a thumbnail existente, salvo pedido de alteração. Criar imagem nova apenas se necessária ou solicitada, preservando a identidade visual.
8. Validar conteúdo, fontes, links, numeração e qualidade visual. Submeter materiais ao autor quando a aprovação ainda não estiver explícita; publicar apenas os artefatos autorizados. Antes de publicar ou atualizar a descrição autorizada no YouTube, conferir o link canônico do repositório e o link direto do PDF no diretório `EPNN/`; corrigir links obsoletos sem alterar o restante da descrição. Não modificar conteúdo no YouTube sem pedido específico.

## Organização do repositório

Repositório canônico: [ozsp12/pensamentos_aleatorios](https://github.com/ozsp12/pensamentos_aleatorios). O Master mantém este fluxo e suas revisões.

- README principal público, sintético: título, apresentação, canal educacional, catálogo com uma linha por episódio e seção Sobre o autor, seguindo o padrão dos demais repositórios de Oz.
- Em `EPNN/`: PDF `Pensamentos_Aleatorios_EPNN.pdf`, README com título, link do vídeo, PDF, capítulos temporizados e referências; guardar também fontes e figuras próprias necessárias à reprodução do documento. Não criar pastas vazias ou publicar conteúdo ainda não validado.
- Em `assets/`: thumbnails reutilizáveis, vinhetas e outros recursos já autorizados. Verificar tamanho e estratégia de armazenamento antes de incorporar mídias extensas.
- Em `agents/`: diretrizes, diagrama de produção, modelo de documento e checklist. O catálogo público pode conter apenas um link discreto para estas instruções internas.

## Checklist de entrega

- [ ] Link do vídeo e transcrição disponíveis; capítulos em ordem cronológica, timestamps conferidos.
- [ ] Afirmações verificadas, inferências qualificadas e erratas fundamentadas.
- [ ] Figuras originais ou devidamente autorizadas, legíveis, semanticamente corretas e com legenda.
- [ ] Referências numeradas por primeira aparição, compatíveis com as citações e links funcionais.
- [ ] PDF renderizado, conferido página a página: sem colisões, clipping, texto pequeno, sangrias ou páginas vazias involuntárias.
- [ ] PDF, fontes, README e links do episódio consistentes; aprovação do autor e versão do repositório verificadas.
