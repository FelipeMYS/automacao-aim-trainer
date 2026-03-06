# Bot para Aim Trainer - PyAutoGUI

Este projeto automatiza o teste de reflexos Aim Trainer do site Human Benchmark utilizando a biblioteca PyAutoGUI para visão computacional e controle de periféricos.

## Estrutura do Projeto

O projeto é dividido em dois scripts principais para garantir a precisão das coordenadas e a execução da automação:

### 1. Script Auxiliar (`auxiliar.py`)
Este script é fundamental para a configuração inicial do ambiente. Ele utiliza um tempo de espera de 5 segundos para permitir que o usuário posicione o mouse nos limites da área do jogo e capture as coordenadas no terminal.
* **Utilidade**: Captura as coordenadas exatas `Point(x, y)` dos cantos superior esquerdo e inferior direito do navegador.
* **Processo**: Fornece os valores necessários para calcular a `width` (largura) e `height` (altura) da região de captura no script principal.

### 2. Script Principal (`main.py`)
O script executa o fluxo completo da tarefa:
* **Inicialização**: Abre o navegador Firefox, acessa a URL do teste e aguarda o carregamento.
* **Início**: Realiza um clique inicial na posição central para começar o desafio.
* **Definição de Região**: Utiliza os dados obtidos pelo `auxiliar.py` para delimitar a área útil (Left: 430, Top: 137, Width: 1058, Height: 530).
* **Loop de Execução**: Percorre um ciclo de 30 repetições para completar o jogo.

## Lógica Interna

Para cada um dos 30 alvos, o código opera sob uma estrutura de repetição `while True`:
* **Captura**: Tira um screenshot apenas da `region` definida, otimizando o processamento ao ignorar áreas externas do monitor.
* **Localização**: Utiliza a função `pag.locate()` para encontrar o arquivo `alvoaimtest.png` dentro da captura.
* **Ajuste de Confiança**: Durante o desenvolvimento, o parâmetro `confidence` foi alterado de 0.9 para 0.7. O valor de **0.7** demonstrou ser o ideal para o reconhecimento estável e funcional.
* **Cálculo de Clique**: A função `pag.center()` extrai as coordenadas do meio da imagem encontrada. O clique final soma esses valores às coordenadas de `left` e `top` para atingir a posição absoluta correta na tela.

## Tecnologias Utilizadas

* **Python 3.13**
* **PyAutoGUI**: Captura de tela e simulação de cliques.
* **OpenCV**: Suporte ao parâmetro de confiança (`confidence`).

## Como Utilizar

1. Execute o `auxiliar.py` para confirmar as coordenadas do seu monitor.
2. Certifique-se de que o arquivo `alvoaimtest.png` esteja no mesmo diretório do script.
3. Instale as dependências: `pip install pyautogui opencv-python`.
4. Execute o `main.py`.