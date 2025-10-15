# AWS SQS JSON Loader

Este é um script Python simples que demonstra como ler dados de um arquivo JSON, filtrar esses dados e enviar mensagens para uma fila do Amazon Simple Queue Service (SQS).

O objetivo deste repositório é servir como um exemplo prático por conta de uma questão relacionada ao meu artigo

## Como Funciona

O script `sqs.py`realiza as seguintes ações:

1.  Lê um arquivo JSON local (ex: `test.json`) que contém uma lista de empresas.
2.  Itera sobre cada empresa na lista.
3.  Verifica se a chave `"isHiring"` é `true`.
4.  Se for `true`, ele envia o valor da chave `"name"` como uma nova mensagem para a fila SQS especificada.

(Você pode utilizar isso como base para você inserir suas entidades na sua própria SQS)

## Pré-requisitos

-   Python 3.x
-   Biblioteca `boto3` (`pip install boto3`)
-   Credenciais da AWS configuradas no seu ambiente (via `aws configure` ou variáveis de ambiente).
-   Uma fila SQS já criada na sua conta AWS.

## Configuração

1.  **Clone o Repositório:**
    ```bash
    git clone [https://github.com/gabrijoa/JSON-TO-SQS-SAMPLE.git](https://github.com/gabrijoa/JSON-TO-SQS-SAMPLE.git)
    cd JSON-TO-SQS-SAMPLE
    ```

2.  **Edite o Script:**
    Abra o arquivo Python e atualize as seguintes variáveis com seus próprios valores:
    ```python
    # Altere para o caminho do seu arquivo JSON
    JSON_FILE_PATH = 'test.json'
    # Altere para a URL completa da sua fila SQS
    QUEUE_URL = 'URL_DA_SUA_FILA_AQUI'
    # Altere para a sua região da AWS (ex: 'us-east-1')
    AWS_REGION = 'SUA_REGIAO_AQUI'
    ```

3.  **Prepare seu Arquivo JSON:**
    Certifique-se de que seu arquivo JSON (`test.json`) está na mesma pasta e segue a estrutura esperada.

## Execução

Para rodar o script, execute o seguinte comando no seu terminal:

```bash
python send_to_sqs.py