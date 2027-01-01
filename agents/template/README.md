# Template editorial do PDF

O modelo visual reproduz o padrão do [EP 01](../../ep_01/Pensamentos_Aleatorios_EP01.pdf):
A4 vertical; margens laterais de 48 pt; cabeçalho com régua fina,
identificação da série e timestamp do capítulo; numeração centralizada no
rodapé, inclusive na capa. O leiaute foi reconstruído a partir do PDF publicado,
pois o episódio 01 não possui fonte editável neste repositório.

## Composição

| Elemento | Padrão |
| --- | --- |
| Capa | Título em DejaVu Serif Bold (aprox. 34 pt), bloco autoral, edição, ilustração conceitual e resumo justificado |
| Identificação | Osvaldo L. Santos-Pereira, PhD · Instituto de Física, Universidade Federal do Rio de Janeiro (UFRJ) · olsp@if.ufrj.br · ORCID 0000-0003-2231-517X |
| Capítulos | Um por página, quando possível; identificação CAPÍTULO NN em verde-petróleo e título em DejaVu Serif Bold (23 pt) |
| Figura | Um recurso conceitual específico por capítulo, fundo claro, preferencialmente diagramas, esquemas ou gráficos; legenda abaixo em sans-serif de 9 pt |
| Texto | DejaVu Serif 12,1 pt, entrelinha 18,2 pt; parágrafos justificados, com margem e espaçamento uniformes |
| Cores | Título #203943, destaque #427A77, texto #20262B, secundário #54616B; área gráfica clara #F2EEE4 |
| Referências | Página(s) própria(s); DejaVu Serif 9 pt, numeração por ordem de primeira citação, DOI/URLs clicáveis |
| Erratas | Se houver, seção própria antes das referências; trecho original, timestamp, correção, justificativa e referências |

Não reduzir fontes indiscriminadamente para acomodar textos. Editar a redação
ou dividir o assunto em páginas de continuação quando o conteúdo exigir.
Títulos extensos devem ocupar somente o espaço necessário, sem tocar a figura.
O número de páginas é determinado pela transcrição, não pelo EP 01.

## Reprodução

O gerador usa Python 3, ReportLab e fontes DejaVu (disponíveis em Linux com
`fonts-dejavu-core`). Os arquivos de imagem devem ficar acessíveis relativamente
ao JSON de entrada. Fornecer os capítulos e os recursos de cada episódio
somente após validação editorial.

```bash
python -m pip install -r agents/template/requirements.txt
python agents/template/render.py agents/template/modelo.json agents/template/Modelo_Pensamentos_Aleatorios.pdf --modelo
python agents/template/render.py ep_02/documento.json ep_02/Pensamentos_Aleatorios_EP02.pdf
```

O modo `--modelo` é exclusivamente uma demonstração: usa campos editoriais em vez
de fatos ou timestamps fictícios, e desenha um esquema genérico. Um episódio real
exige número, data da edição, URL do vídeo, fontes e figuras efetivas. A entrada
`documento.json` segue a estrutura de [modelo.json](modelo.json); não reutilizar
a figura ilustrativa no documento definitivo. Cada capítulo contém título,
timestamp (MM:SS ou HH:MM:SS), caminho de imagem, legenda e parágrafos.
As referências fornecem descrição bibliográfica e URL. A numeração é implícita
pela ordem do JSON. Erratas são opcionais, mas obrigatórias quando houver
correções genuínas; o timestamp pode ser nulo apenas se não puder ser verificado.
O gerador permite links clicáveis e verifica ordem temporal, citações e
overflow. Texto de referências usa a sintaxe [N] ou [N, M].

**Controle final:** abrir e renderizar o PDF; revisar todas as páginas em
tamanho legível. Conferir a correspondência da figura com a legenda, as
referências com o texto e os tempos com a transcrição. O resultado automático
não substitui revisão científica nem aprovação editorial.
