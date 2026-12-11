# LAM+ LineScan QC

**Controle de qualidade e composição de dados de cor Avaatech Line Scan.**

O LAM+ LineScan QC é um aplicativo local em Streamlit para cadastrar seções Avaatech, definir geometria física e recortes de análise, realizar QC manual e montar perfis compostos de cor.

## Início rápido

1. Extraia o pacote do Windows para uma pasta permanente.
2. Execute `Instalar_LAMplus.bat` e aguarde a instalação das dependências.
3. Abra o atalho **LAM+ LineScan QC** na área de trabalho.
4. Selecione Português ou English na barra lateral.

## Guias rápidos e tutoriais em vídeo

A barra lateral do aplicativo disponibiliza downloads diretos dos manuais e tutoriais:

- **Manual do usuário (português):** `resources/Manual_LAMplus_LineScan_QC_PT.pdf`
- **User manual (English):** `resources/Manual_LAMplus_LineScan_QC_EN.pdf`
- **Tutorial em vídeo (português):** `resources/LAMplus_Tutorial_PT.mp4`
- **Video tutorial (English):** `resources/LAMplus_Tutorial_EN.mp4`

Os vídeos já possuem legendas incorporadas. Não é necessário baixar arquivos de legenda separados.

## Fluxo de trabalho

1. **Cadastro de seções:** registre um ID único e carregue o TXT/CSV de cores Avaatech. A imagem Line Scan correspondente é opcional para o processamento numérico.
2. **Seções e QC:** defina Real Top, Real Base, TXT Local Origin, Crop Top e Crop Base. Registre manualmente intervalos QC, motivo e ação.
3. **Composite:** reúna as seções usando a geometria física, confira os totais QC/CLEAN e revise gaps e sobreposições.
4. **Exportação:** prepare e baixe Composite QC TXT, Composite CLEAN TXT, relatório TXT e pacote ZIP.

## Semântica do QC

- `Flag 0`: não marcado manualmente.
- `Flag 1`: dentro de um intervalo QC manual.
- `EXCLUDE`: as medições marcadas são removidas do CLEAN.
- `MARK`: as medições marcadas permanecem no CLEAN e são destacadas para rastreabilidade.
- A saída QC mantém as medições recortadas e os campos de rastreabilidade do QC.

## Salvaguardas científicas

O aplicativo não interpola, não preenche gaps físicos, não suaviza, não detecta cracks automaticamente e não modifica silenciosamente as medições RGB/CIELAB originais. As decisões QC são manuais. Sobreposições físicas bloqueiam a exportação até que a geometria seja corrigida.

## Requisitos

- Windows 10/11 para o inicializador e instalador fornecidos.
- Python 3.12 (instalado pelo usuário ou disponível ao instalador, conforme a configuração do pacote).
- Arquivos Avaatech TXT/CSV com os campos `Position[mm]`, `Red`, `Green`, `Blue`, `l*`, `a*` e `b*`.

## Versão

**v1.2.0** — refinamentos da interface bilíngue, logo na barra lateral e manuais/tutoriais integrados. Consulte `CHANGELOG.md`.

## Citação e licença

Consulte `CITATION.cff` e `LICENSE`.
