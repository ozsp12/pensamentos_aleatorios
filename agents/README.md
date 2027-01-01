# Diretrizes de produção editorial

Esta pasta contém as instruções operacionais da série **Pensamentos Aleatórios**.
O Master mantém a política editorial, a identidade visual e o repositório;
os chats de episódio executam a produção de cada material. Oz decide a pauta,
grava e publica o vídeo, fornece a transcrição e valida o material editorial.

## Fluxo de produção

```mermaid
flowchart TD
    A["Oz + Master: discussão da pauta"] --> B["Pesquisa preliminar e referências"]
    B --> C["Oz: gravação livre e publicação no YouTube"]
    C --> D{"Transcrição autêntica e timestamps disponíveis?"}
    D -- Não --> E["Solicitar transcrição temporizada; aguardar"]
    E --> D
    D -- Sim --> F["Revisão: afirmações, evidências, opiniões e erros"]
    F --> G["Capítulos cronológicos e ilustrações conceituais"]
    G --> H["PDF complementar + referências + erratas, se houver"]
    F --> I["Título, descrição e capítulos do YouTube"]
    H --> J["Validação científica, editorial e visual"]
    I --> J
    J -- Ajustes --> F
    J -- Aprovado --> K["Atualizar pasta EPNN e README principal"]
    K --> L["Master: verificar links e consolidar padrão"]
```

A transcrição é a fonte primária do episódio. A pauta orienta a pesquisa, mas
não substitui o que foi efetivamente dito. Um link sem transcrição verificável
não autoriza redigir um resumo como se o conteúdo tivesse sido examinado.
A aprovação editorial de Oz precede a publicação dos materiais finais;
não editar o vídeo ou suas informações no YouTube sem autorização explícita.

## Arquivos de referência

- [Instruções para agentes](AGENTS.md): ponto de entrada para o trabalho editorial.
- [Skill editorial](SKILL.md): regras normativas.
- [Template do PDF](template/README.md): composição, formato, código e validação.
- [Modelo visual (PDF)](template/Modelo_Pensamentos_Aleatorios.pdf): demonstração do leiaute, não um episódio.
- [EP 01](../EP01/): precedente editorial efetivamente publicado.

O README principal é um catálogo público, não um backlog: uma linha por episódio,
links para o vídeo e PDF e a seção Sobre o autor. Não criar pastas públicas de
episódios sem materiais finalizados.
