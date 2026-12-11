# LAM+ LineScan QC

Aplicativo local para controle de qualidade de dados de cor do Avaatech Line Scan e montagem de sequências compostas de testemunhos sedimentares.

**Autor:** Igor Martins Venancio Padilha de Oliveira  
**ORCID:** https://orcid.org/0000-0003-3118-4247  
**Afiliação:** Laboratório de Análise Multiespectral e Inteligência Artificial para Sedimentos (LAM+), Universidade Federal Fluminense (UFF), Brasil.

## Versão 1.1.0

Esta versão apresenta melhorias incrementais ao fluxo de trabalho da v1.0.0, incluindo refinamentos na visualização e no gerenciamento dos intervalos QC manuais. Não introduz QC automatizado nem novas transformações científicas.

## Funcionalidades

- Cadastro de múltiplas seções e associação entre TXT de cores Avaatech e imagem Line Scan correspondente (imagem opcional para processamento numérico).
- Definição da geometria física por `Real Top`, `Real Base` e `Local Origin`.
- Recorte por `Crop Top` e `Crop Base` na escala local `Position[mm]`.
- Registro manual de intervalos QC, com motivo e ação explícita.
- Inspeção da imagem com marcações de Crop/QC e dos perfis CIELAB ou RGB.
- Montagem do Composite, preservando gaps naturais e identificando sobreposições.
- Exportação de Composite QC e CLEAN em TXT, relatório de processamento e ZIP com TXT individuais por seção.

## Flags QC e ações no CLEAN

- `QC_Flag = 0`: medição não incluída em um intervalo QC marcado manualmente.
- `QC_Flag = 1`: medição pertencente a um intervalo QC definido manualmente. Ela permanece no arquivo QC.
- `QC_Action = MARK` (*Apenas marcar*): o intervalo é sinalizado para revisão, mas as medições permanecem visíveis no perfil CLEAN e são mantidas na exportação CLEAN.
- `QC_Action = EXCLUDE` (*Excluir do CLEAN*): o intervalo é sinalizado e suas medições são excluídas do perfil CLEAN e da exportação CLEAN.
- A ação padrão para intervalos novos ou legados é `EXCLUDE`.

O arquivo QC preserva todas as medições recortadas, inclusive as sinalizadas, e registra flag, motivo e ação. O arquivo CLEAN exclui somente as medições com `QC_Action = EXCLUDE`. Portanto, `Flag 1` não significa necessariamente exclusão do CLEAN.

## Princípios científicos e de integridade dos dados

- Os valores originais de RGB e CIELAB são preservados.
- Os intervalos QC são definidos manualmente; o programa não detecta automaticamente cracks ou outras perturbações.
- Não há interpolação, suavização, substituição ou preenchimento de medições ausentes/excluídas.
- Gaps físicos naturais são preservados, sem criação de medições sintéticas.
- A posição física no composite é calculada por:

  `Composite Position = Real Top + (Local Position - Local Origin)`

- Crop e intervalos QC usam a escala local `Position[mm]`.
- Sobreposições físicas bloqueiam a exportação até serem corrigidas.

## Instalação no Windows

1. Extraia o ZIP para uma pasta permanente.
2. Instale Python 3.12 e disponibilize-o no `PATH`.
3. Execute `Instalar_LAMplus.bat`.
4. Abra pelo atalho `LAM+ LineScan QC` criado na Área de Trabalho.
5. Se necessário, execute `Abrir_LAMplus.bat` na pasta de instalação.

## Citação

Utilize a citação específica da versão empregada no trabalho. O DOI conceitual do Zenodo representa todas as versões e direciona para a mais recente:

**DOI conceitual:** https://doi.org/10.5281/zenodo.25088966

Repositório: https://github.com/ivenancio/LAMplus-LineScan-QC

O DOI específico da v1.1.0 será acrescentado após a publicação dessa versão no Zenodo.

## Licença

Licença MIT. Consulte [LICENSE](LICENSE).
