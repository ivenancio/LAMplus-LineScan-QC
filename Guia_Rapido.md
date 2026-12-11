# Guia rápido — LAM+ LineScan QC

1. **Cadastro de seções:** na primeira aba, informe o ID da seção, selecione o TXT de cores Avaatech e, se disponível, associe a imagem Line Scan correspondente. Confirme o cadastro. Repita para todas as seções do testemunho.
2. **Geometria:** na aba Seções e QC, selecione a seção ativa e confira `Real Top`, `Real Base` e `Local Origin`. `Real Top` e `Real Base` posicionam a seção na sequência física; `Local Origin` alinha a coordenada local do TXT com a posição física.
3. **Crop:** defina `Crop Top` e `Crop Base` usando a escala local `Position[mm]`.
4. **QC manual:** insira os intervalos de qualidade reduzida na tabela, indicando início, fim e motivo (`CRACK`, `VOID`, `DISTURBANCE`, `LOW_QUALITY` ou `OTHER`). Clique em **Aplicar alterações de Crop e QC**.
5. **Composite:** depois de revisar todas as seções, clique em **Gerar Composite**. Confira o perfil e a tabela de gaps/sobreposições. Gaps naturais são preservados; sobreposições bloqueiam a exportação.
6. **Exportação:** na aba Exportação, clique em **Preparar arquivos para exportação**. Depois baixe Composite QC, Composite CLEAN, relatório de processamento ou ZIP completo.

## Flags

- `Flag 0`: medição não marcada; permanece no QC e no CLEAN.
- `Flag 1`: medição dentro de intervalo QC manual; permanece no QC e é excluída do CLEAN.

O programa não executa detecção automática de cracks, não interpola, não suaviza e não substitui valores RGB/CIELAB. A exportação contém arquivos TXT; não são geradas planilhas XLSX nem imagem composta PNG.
