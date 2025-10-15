import json
import boto3
from botocore.exceptions import ClientError

# --- Configuração ---
JSON_FILE_PATH = 'test.json'  # Altere para o caminho do seu arquivo
QUEUE_URL = ''      # Altere para a URL da sua fila SQS
AWS_REGION = ''     # Altere para a sua região

# --- Lógica ---
try:
    sqs = boto3.client('sqs', region_name=AWS_REGION)

    with open(JSON_FILE_PATH, 'r', encoding='utf-8') as f:
        companies = json.load(f)

    for company in companies:
        # Verifica se 'isHiring' é True e se a chave 'name' existe (a fila só aceita company que possua ishiring = true)
        if company.get('isHiring') and 'name' in company:
            
            name = company['name']

            # Envia a mensagem para a fila SQS
            sqs.send_message(
                QueueUrl=QUEUE_URL,
                MessageBody=name
            )
            print(f"Enviado: {name}")

    print("\nProcesso concluído.")

except FileNotFoundError:
    print(f"Erro: O arquivo {JSON_FILE_PATH} não foi encontrado.")
except ClientError as e:
    print(f"Erro ao enviar mensagem para o SQS: {e}")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")