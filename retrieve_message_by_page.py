from azure.storage.queue import QueueClient
from dotenv import load_dotenv
import os


load_dotenv()

connect_str = (
    "DefaultEndpointsProtocol=http;"
    f"AccountName={os.getenv('ACCOUNT_NAME')};"
    f"AccountKey={os.getenv('ACCOUNT_KEY')};"
    f"QueueEndpoint={os.getenv('QUEUE_ENDPOINT')};"
)

queue_name = os.getenv('QUEUE_NAME')
queue_client = QueueClient.from_connection_string(connect_str, queue_name)


numbers_above = []
numbers_under = []

try:
    
    messages = queue_client.receive_messages(
        visibility_timeout=30,
        messages_per_page=int(os.getenv('MESSAGES_PER_PAGE'))
    )

    for i, page in enumerate(messages.by_page(), start=1):
        print(f'Processando a  págigna {i} da fila...')
        for i, msg in enumerate(page, start=1):
            number = msg.content
            print(f"[{i}] Conteúdo={number}")
            if int(msg.content) > 50:
                numbers_above.append(number)
            else:
                numbers_under.append(number)

            queue_client.delete_message(msg.id, msg.pop_receipt)
            numbers_above.clear()
            numbers_under.clear()

        print(f'os números maiores que 50 são {len(numbers_above)}, E são: {numbers_above}')
        print(f'os números menores que 50 são {len(numbers_under)}, E são: {numbers_under}')
        print("Mensagens processadas e já apagadas da fila...")

    print('A fila está vázia, encerrando o processamento...')

except Exception as e:
    print(f'Erro encontrado ao processar as mensagens: {e}')
