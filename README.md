# APS Chat

Projeto de chat em Python desenvolvido para comunicação em rede local. A aplicação possui um servidor TCP que recebe mensagens de vários clientes e uma interface gráfica inspirada no MSN Messenger feita com Tkinter.

## Funcionalidades

- Chat entre múltiplos usuários conectados ao mesmo servidor.
- Interface gráfica para o cliente com tela de login e janela de conversa.
- Envio e recebimento de mensagens em tempo real usando sockets TCP.
- Registro das conversas do servidor no arquivo `chat_log.txt`.
- Notificações de entrada e saída de usuários no chat.

## Arquivos do projeto

- `chat_cliente_msn.py`: cliente com interface gráfica em Tkinter.
- `chat_server.py`: servidor principal do chat.
- `chat_server_log.py`: versão do servidor com registro de logs.
- `.gitignore`: ignora arquivos temporários, cache Python, ambiente virtual e logs.

## Requisitos

- Python 3 instalado.
- Tkinter disponível no Python.

O projeto usa apenas bibliotecas padrão do Python:

- `socket`
- `threading`
- `tkinter`
- `datetime`
- `random`

## Como executar

Primeiro, inicie o servidor:

```bash
python chat_server.py
```

O servidor ficará disponível na porta `12345`.

Depois, em outro terminal ou em outro computador na mesma rede, execute o cliente:

```bash
python chat_cliente_msn.py
```

Na tela inicial do cliente, informe:

- seu nome de exibição;
- o endereço IP do computador onde o servidor está rodando.

Se o servidor e o cliente estiverem no mesmo computador, use:

```text
127.0.0.1
```

## Uso em rede local

Para conversar entre computadores diferentes:

1. Execute o servidor em um computador.
2. Descubra o IP local desse computador.
3. Execute o cliente nos outros computadores.
4. Informe o IP do servidor na tela de login.

No Windows, o IP local pode ser encontrado com:

```bash
ipconfig
```

Procure pelo endereço IPv4 da rede que está sendo usada.

## Observações

- A porta usada pelo projeto é `12345`.
- O firewall do sistema pode solicitar permissão para permitir conexões de rede.
- O arquivo `chat_log.txt` é gerado automaticamente pelo servidor e não é enviado para o GitHub.

## Autor

Projeto publicado no GitHub em:

<https://github.com/CorreaDev04/APS-CHAT>
