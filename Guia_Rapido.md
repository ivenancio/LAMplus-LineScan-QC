# Guia rápido — LAM+ LineScan QC v1.1.0

## 1. Cadastro
1. Informe o identificador do projeto/testemunho.
2. Cadastre cada seção com seu arquivo TXT do Avaatech.
3. Associe a imagem Line Scan correspondente quando disponível.

## 2. Geometria e recorte
1. Confira `Real Top` e `Real Base` na sequência física.
2. Confira `Local Origin`, que alinha a coordenada local do TXT ao topo físico.
3. Defina `Crop Top` e `Crop Base` na coordenada local `Position[mm]`.
4. Confira a imagem e o perfil de cor antes de aplicar o QC.

A posição composta é calculada como `Real Top + (Local Position - Local Origin)`.

## 3. Intervalos QC manuais
Cada intervalo requer início, fim, motivo e ação. Edite as linhas e clique em **Aplicar intervalos QC** para confirmar.

- **Apenas marcar (`MARK`)**: define `QC_Flag = 1`, mas mantém os dados no perfil e no arquivo CLEAN.
- **Excluir do CLEAN (`EXCLUDE`)**: define `QC_Flag = 1` e remove os dados do perfil e do arquivo CLEAN.
- A ação padrão é `EXCLUDE`.
- O arquivo QC mantém os dados marcados em ambos os casos.

`Flag 1` indica que o intervalo foi sinalizado; a ação determina se os dados são excluídos do CLEAN.

## 4. Composite e exportação
1. Gere o Composite.
2. Confira gaps e sobreposições físicas. Sobreposições bloqueiam a exportação.
3. Selecione CIELAB ou RGB para visualizar o perfil.
4. Prepare os arquivos de exportação e baixe os TXT ou o ZIP.

O pacote de resultados contém Composite QC, Composite CLEAN, relatório de processamento e arquivos QC individuais por seção. Não contém imagens ou planilhas.
