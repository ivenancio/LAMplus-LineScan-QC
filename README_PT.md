# LAM+ LineScan QC

Aplicativo local para controle de qualidade de dados de cor do Avaatech Line Scan e montagem de sequências compostas de testemunhos sedimentares.

**Autor:** Igor Martins Venancio Padilha de Oliveira  
**ORCID:** https://orcid.org/0000-0003-3118-4247  
**Afiliação:** Laboratório de Análise Multiespectral e Inteligência Artificial para Sedimentos (LAM+), Universidade Federal Fluminense (UFF), Brazil

## Funcionalidades

- Cadastro de múltiplas seções e associação entre TXT de cores Avaatech e imagem Line Scan correspondente (imagem opcional para processamento numérico).
- Definição da geometria física por `Real Top`, `Real Base` e `Local Origin`.
- Recorte por `Crop Top` e `Crop Base` na escala local `Position[mm]`.
- Registro manual de intervalos QC e seus motivos.
- Inspeção da imagem com marcações de Crop/QC e dos perfis de cor.
- Montagem do Composite, preservando gaps naturais e identificando sobreposições.
- Exportação de Composite QC e CLEAN em TXT, relatório de processamento e ZIP com TXT individuais por seção.

## Regras de processamento

- `Flag 0`: dado não marcado como qualidade reduzida; permanece nos conjuntos QC e CLEAN.
- `Flag 1`: dado dentro de intervalo QC definido pelo usuário; permanece em QC e é excluído de CLEAN.
- Os valores RGB e CIELAB originais são preservados.
- O QC é manual; não há detecção automática de cracks ou outras perturbações.
- Não há interpolação, suavização, substituição ou preenchimento de medições.
- Gaps físicos naturais são preservados, sem criação de medições sintéticas.
- `Composite Position = Real Top + (Local Position - Local Origin)`.
- Crop e intervalos QC usam a escala local `Position[mm]`.
- Sobreposições físicas bloqueiam a exportação até serem corrigidas.

## Instalação no Windows

1. Extraia o ZIP para uma pasta permanente.
2. Instale Python 3.12 e disponibilize-o no `PATH`.
3. Execute `Instalar_LAMplus.bat`.
4. Abra pelo atalho `LAM+ LineScan QC` criado na Área de Trabalho.
5. Se necessário, execute `Abrir_LAMplus.bat` diretamente na pasta do programa.

O aplicativo é executado localmente e abre no navegador. Mantenha a janela de terminal aberta durante o uso.

## Responsabilidade científica

O software aplica a geometria, os limites de Crop e os intervalos QC informados pelo usuário. A conferência da associação entre arquivos e imagens, da geometria física, da interpretação dos intervalos QC e da adequação dos dados à pergunta científica continua sendo responsabilidade do usuário. Preserve sempre cópias intactas dos arquivos originais do instrumento.

## Licença

Este software é distribuído sob a **Licença MIT**. Consulte [`LICENSE`](LICENSE).
