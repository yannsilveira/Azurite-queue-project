from azure.storage.queue import QueueClient
import os
from dotenv import load_dotenv

load_dotenv()

connect_str = (
    "DefaultEndpointsProtocol=http;"
    f"AccountName={os.getenv('ACCOUNT_NAME')};"
    f"AccountKey={os.getenv('ACCOUNT_KEY')};"
    f"QueueEndpoint={os.getenv('QUEUE_ENDPOINT')};"
)
    

queue_name = os.getenv('QUEUE_NAME')
queue_client = QueueClient.from_connection_string(connect_str, queue_name)

try:
    queue_client.create_queue()
except Exception as e:
    print(f'Erro ao criar uma nova fila: {e}')
finally:
    print('Fila já existente...')

for i in [10, 25, 55, 70, 42, 83, 7, 91, 19, 61, 
37, 4, 64, 28, 97, 15, 73, 2, 46, 88, 
32, 5, 99, 58, 17, 11, 40, 68, 22, 84, 
6, 53, 26, 93, 12, 65, 1, 78, 30, 48, 
14, 57, 9, 95, 34, 8, 20, 27, 31, 36, 
41, 44, 49, 50, 52, 59, 60, 62, 67, 71, 
74, 76, 79, 82, 85, 87, 90, 92, 94, 96, 
100]:
    queue_client.send_message(str(i))

print("Mensagens inseridas!")
    

