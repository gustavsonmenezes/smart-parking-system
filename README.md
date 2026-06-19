## Sistema Inteligente de Estacionamento com IoT




Visão Geral

Este projeto apresenta um Sistema Inteligente de Estacionamento desenvolvido com foco em Internet das Coisas (IoT) para otimizar a gestão de vagas, reduzir o tempo de espera dos usuários e automatizar processos de controle e cobrança. A solução integra hardware embarcado (ESP32) com uma aplicação web (Flask) e serviços de pagamento digital (Mercado Pago), proporcionando uma experiência eficiente tanto para os motoristas quanto para os administradores do estacionamento.

### Funcionalidades

• Controle Automatizado: Sensores ultrassônicos na entrada e saída detectam veículos e acionam cancelas via servomotores.

• Monitoramento de Vagas: O ESP32 contabiliza as vagas disponíveis e envia dados em tempo real para o backend.

• Gestão Web: Dashboard intuitiva para operadores acompanharem o status do estacionamento e gerarem cobranças.

• Pagamento Digital: Integração com a API do Mercado Pago para geração de QR Codes/links de pagamento e confirmação via webhook.

• Liberação Condicional: A saída do veículo é liberada apenas após a confirmação do pagamento.

• Notificações: Integração com a API do Telegram Bot para envio de notificações automáticas.

### Arquitetura do Sistema

O sistema é composto por cinco módulos principais:

1. ESP32: Responsável pela detecção de veículos, acionamento de cancelas e contagem de vagas.

2. Backend Flask: Processa dados do ESP32, gerencia o banco de dados e integra-se com APIs externas.

3. Banco de Dados SQLite: Armazena registros de movimentações, status de vagas e informações de pagamentos.

4. Dashboard Web: Interface para o operador gerenciar o estacionamento e realizar cobranças.

5. Integrações Externas: Mercado Pago (pagamentos) e Telegram (notificações).

### Tecnologias Utilizadas

• Hardware: ESP32, Sensores Ultrassônicos, Servomotores.

• Linguagem de Programação: Python.

• Framework Web: Flask.

• Banco de Dados: SQLite.

• APIs: Mercado Pago API, Telegram Bot API.

• Frontend: HTML, CSS, JavaScript.


### Como Rodar o Projeto (Exemplo Básico)

Para configurar e executar o projeto, siga os passos abaixo:

Pré-requisitos

• Python 3.x

• ESP-IDF (para programação do ESP32)

• Bibliotecas Python (Flask, etc.)

• Conta no Mercado Pago e credenciais de API

• Token de Bot do Telegram

### Configuração do Hardware (ESP32)

1. Conecte os sensores ultrassônicos e servomotores ao ESP32 conforme o diagrama do projeto.

2. Carregue o firmware do ESP32 (disponível na pasta firmware/esp32) utilizando o ESP-IDF.

3. Configure as credenciais Wi-Fi e o endpoint da API Flask no código do ESP32.

### Configuração do Backend (Flask)

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

2. Crie e ative um ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate
```
3. Instale as dependências:
```bash
pip install -r requirements.txt
```

### Acesso à Dashboard

Após iniciar o backend, acesse a dashboard web através do navegador no endereço http://127.0.0.1:5000 (ou a porta configurada ).

### Trabalhos Futuros

• Reconhecimento de Placas: Implementação de sistemas de visão computacional para identificação automática de veículos.

• Aplicativo Móvel: Desenvolvimento de um aplicativo dedicado para usuários finais, com funcionalidades como reserva de vagas e acompanhamento em tempo real.

• Relatórios Financeiros: Geração de relatórios detalhados e estatísticas a partir dos dados de movimentação e pagamento.

• Suporte Multi-Entrada/Saída: Adaptação do sistema para operar em estacionamentos de grande porte com múltiplas entradas e saídas.

### Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.


