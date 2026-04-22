import os
import pika
from dotenv import load_dotenv

# Carrega as credenciais de forma segura do arquivo .env na raiz
load_dotenv()

def main():
    amqp_url = os.getenv("AMQP_URL")
    if not amqp_url:
        print("[ERRO] Variável AMQP_URL não encontrada no arquivo .env.")
        return

    print("[INFO] Iniciando conexão segura (TLS) com o cluster RabbitMQ...")

    connection = None
    try:
        parameters = pika.URLParameters(amqp_url)
        connection = pika.BlockingConnection(parameters)
        channel = connection.channel()

        # Garantia de infraestrutura
        queue_name = "hello_world_daniel"
        channel.queue_declare(queue=queue_name, durable=False)

        # Payload
        mensagem = "Hello World RabbitMQ - Teste de Mensagem e Sistemas Distribuidos"
        
        channel.basic_publish(
            exchange='',
            routing_key=queue_name,
            body=mensagem
        )

        print(f" SUCESSO: Mensagem roteada para a fila '{queue_name}'")
        print(f" Payload Registrado: '{mensagem}'")

    except Exception as e:
        print(f"[ERRO CRÍTICO] Falha na comunicação AMQP: {e}")
    finally:
        # Liberação segura de portas TCP
        if connection and connection.is_open:
            connection.close()
            print("[INFO] Conexão TCP encerrada de forma limpa. Recursos liberados.")

if __name__ == '__main__':
    main()