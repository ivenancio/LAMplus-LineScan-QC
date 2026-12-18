# Projetos locais e autosave

## Onde os projetos são armazenados

Por padrão, os projetos ficam em:

`Documentos/LAMplus_Projects/<ID_do_projeto>_<ID_do_testemunho>/`

Cada projeto contém:

- `project.json`: manifesto com os IDs, estado das seções finalizadas, geometria, Crop, intervalos QC e data do último salvamento.
- `project.json.bak`: versão anterior do manifesto, mantida como recuperação.
- `sections/<ID>/original.txt`: arquivo Avaatech original.
- `sections/<ID>/linescan.*`: imagem original, quando fornecida.

O arquivo `project.json` é pequeno. Os dados TXT e imagens ficam em arquivos separados, portanto não são codificados no JSON nem regravados a cada autosave.

## Quando o programa salva

- **Importação:** os arquivos originais são copiados para a pasta do projeto e o cadastro inicial da seção é registrado.
- **Edição:** alterações de geometria, Crop e QC ficam em memória enquanto a seção está em andamento.
- **Finalização:** o botão **Finalizar seção e salvar** valida a seção e grava seu estado completo no manifesto.
- **Composite:** o momento em que o Composite é gerado é registrado. Os dados do Composite são derivados das seções e podem ser reconstruídos com o botão Gerar Composite.

O programa não grava a cada clique nem usa um temporizador de autosave. Isso evita operações de disco desnecessárias.

## Recuperação

Ao iniciar, o aplicativo procura o último projeto aberto e restaura as seções a partir do manifesto. Se o manifesto principal estiver ilegível, tenta usar `project.json.bak`.

As imagens são carregadas apenas quando a seção correspondente é aberta na aba Seções e QC. Isso reduz o uso de memória ao reabrir projetos com muitas imagens.

## Limite de segurança

Uma seção só incorpora ao projeto as alterações mais recentes depois que o usuário clica em **Finalizar seção e salvar**. Se houver queda de energia antes disso, os ajustes ainda pendentes daquela seção podem ser perdidos. Os arquivos originais importados e o último estado finalizado permanecem no projeto.

## Portabilidade e backup

Para transferir ou fazer backup de um projeto, use o botão **Preparar cópia completa do projeto** na barra lateral e baixe o ZIP gerado. Também é possível fechar o aplicativo e copiar a pasta inteira do projeto para outro local. Não copie apenas `project.json`: os arquivos originais em `sections/` também são necessários.

A cópia ZIP inclui o último estado salvo e os arquivos originais; alterações ainda não finalizadas não entram no pacote. O armazenamento é local e funciona sem conexão com a internet. Uma pasta sincronizada por serviço externo pode ser usada, mas não é necessária para o funcionamento do autosave.
