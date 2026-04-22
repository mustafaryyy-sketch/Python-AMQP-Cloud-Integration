# Python AMQP Cloud Integration

Esta é uma implementação de arquitetura de mensagem em nuvem utilizando o protocolo AMQP. A proposta é demonstrar a integração segura entre uma aplicação Python e um message broker, como o RabbitMQ por exemplo, gerenciado através da infraestrutura como serviço (IaaS) do CloudAMQP.

## Arquitetura e Funcionalidades

O sistema foi desenhado com foco em boas práticas de Engenharia de Software e DevOps:

- **Mensageria Assíncrona e Roteamento:** Implementação de envio de dados para filas gerenciadas na nuvem, garantindo a entrega do payload.

- **Segurança e Criptografia:** Conexão estabelecida exclusivamente via TLS (AMQPS).

- **Proteção de Credenciais:** Isolamento completo de variáveis de ambiente através do arquivo `.env`, impedindo o vazamento de chaves de acesso.

- **Resiliência de Rede:** Tratamento de exceções durante o *handshake* e liberação segura de recursos TCP/IP após a transmissão.

- **Estrutura Modular:** Organização do código-fonte em pacotes padrão do ecossistema Python (`src/amqp`).

## Tecnologias Empregadas

- **Python 3.x:** Linguagem de desenvolvimento.

- **Pika:** Cliente AMQP oficial e recomendado pela equipe do RabbitMQ.

- **Python-dotenv:** Gerenciamento de contexto de segurança e variáveis de ambiente.

- **CloudAMQP:** Provedor do cluster RabbitMQ distribuído.

## Guia de Instalação e Execução

### 1. Clonagem e Configuração do Ambiente

Após clonar este repositório, crie um arquivo chamado `.env` na raiz do projeto contendo a sua URI de conexão fornecida pelo CloudAMQP:

```env
AMQP_URL=amqps://seu_usuario:sua_senha@host.cloudamqp.com/seu_vhost
```

### 2. Instalação das Dependências
O projeto utiliza um arquivo de bloqueio de versões para garantir a compatibilidade em qualquer máquina. Para instalar as bibliotecas, execute:

```bash
pip install -r requirements.txt
```

### 3. Disparo do Sistema
Para iniciar a conexão TLS, declarar a infraestrutura de filas e realizar o roteamento da mensagem, execute o módulo principal:

```bash
python src/amqp/hello_amqp.py
```