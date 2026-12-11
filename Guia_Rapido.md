# Guia rápido — LAM+ LineScan QC v1.2.0

## 1. Cadastro de seções
1. Informe Project ID e Core ID na barra lateral.
2. Cadastre cada seção com seu arquivo TXT/CSV do Avaatech.
3. Associe a imagem Line Scan correspondente quando disponível.

## 2. Geometria e Crop
1. Confira Real Top e Real Base na sequência física.
2. Confira TXT Local Origin, que relaciona a coordenada local do TXT ao topo físico.
3. Defina Crop Top e Crop Base usando Position[mm] local.
4. Aplique as alterações e confira o perfil e a imagem.

A posição composta é calculada como `Real Top + (Local Position - Local Origin)`.

## 3. QC manual
Cada intervalo requer início, fim, motivo e ação. Edite as linhas e clique em **Aplicar intervalos QC**.

- **MARK:** atribui Flag 1, mas mantém os dados no perfil e no conjunto CLEAN.
- **EXCLUDE:** atribui Flag 1 e remove os dados do perfil e do conjunto CLEAN.
- O arquivo QC mantém os dados recortados e os campos de rastreabilidade.

## 4. Composite e exportação
1. Gere o Composite.
2. Confira gaps e sobreposições físicas. Sobreposições bloqueiam a exportação.
3. Selecione CIELAB ou RGB para visualizar o perfil.
4. Prepare os arquivos e baixe Composite QC, Composite CLEAN, relatório e ZIP.

## 5. Ajuda e materiais de apoio
A barra lateral disponibiliza os manuais em português e inglês (PDF) e os tutoriais em vídeo nos dois idiomas (MP4). Os vídeos já incluem legendas incorporadas.
