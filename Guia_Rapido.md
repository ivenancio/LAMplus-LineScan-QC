# Guia rápido — LAM+ LineScan QC v1.3.0

## 1. Criar ou abrir projeto
1. Informe Project ID e Core ID na barra lateral.
2. Clique em **Criar / abrir projeto**.
3. O aplicativo abre o projeto existente ou cria um novo em `Documentos/LAMplus_Projects/`.

O último projeto aberto é recuperado automaticamente quando o aplicativo é iniciado novamente.

## 2. Cadastro de seções
1. Na aba Cadastro de seções, registre um ID único.
2. Carregue o TXT/CSV do Avaatech.
3. Associe a imagem Line Scan correspondente quando disponível.
4. Confirme o cadastro. Os arquivos originais são copiados para a pasta do projeto uma única vez.

## 3. Geometria e Crop
1. Na aba Seções e QC, confira Real Top e Real Base na sequência física.
2. Confira TXT Local Origin, que relaciona a coordenada local do TXT ao topo físico.
3. Defina Crop Top e Crop Base usando Position[mm] local.
4. Clique em **Aplicar alterações de geometria e Crop**.

A posição composta é calculada como `Real Top + (Local Position - Local Origin)`.

## 4. QC manual e salvamento
Cada intervalo requer início, fim, motivo e ação. Edite as linhas e clique em **Aplicar intervalos QC**.

- **MARK:** atribui Flag 1, mas mantém os dados no perfil e no conjunto CLEAN.
- **EXCLUDE:** atribui Flag 1 e remove os dados do perfil e do conjunto CLEAN.
- O arquivo QC mantém os dados recortados e os campos de rastreabilidade.

Depois de concluir a geometria, o Crop e o QC da seção, clique em **Finalizar seção e salvar**. Essa ação registra o estado da seção no projeto. Alterações feitas depois disso precisam ser finalizadas novamente.

## 5. Composite e exportação
1. Finalize todas as seções que farão parte do Composite.
2. Gere o Composite.
3. Confira gaps e sobreposições físicas. Sobreposições bloqueiam a exportação.
4. Selecione CIELAB ou RGB para visualizar o perfil.
5. Prepare os arquivos e baixe Composite QC, Composite CLEAN, relatório e ZIP.

Após reabrir um projeto, gere novamente o Composite a partir das seções salvas.

## 6. Recuperação e backup
Os projetos ficam em `Documentos/LAMplus_Projects/`. Para transferir ou fazer backup, use **Preparar cópia completa do projeto** na barra lateral e baixe o ZIP, ou copie a pasta inteira do projeto, incluindo `project.json` e a pasta `sections`.

O salvamento ocorre ao importar uma seção e ao clicar em **Finalizar seção e salvar**. Se houver queda de energia antes de finalizar a seção em andamento, os ajustes ainda pendentes dessa seção podem ser perdidos. Os arquivos originais importados e as seções anteriormente finalizadas permanecem salvos.

A barra lateral também disponibiliza os manuais em português e inglês (PDF) e os tutoriais em vídeo nos dois idiomas (MP4).
