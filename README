# Projeto FCCPD – Arquitetura Distribuída com Concorrência e Paralelismo

Este projeto implementa um **servidor distribuído** em Python que aceita múltiplos clientes via **socket TCP**.  
Ele demonstra o uso de:
- **Threads** → para tratar várias conexões simultâneas.  
- **Processos (paralelismo)** → para cálculos pesados em múltiplos núcleos.  
- **Sincronização** → controle de estatísticas de forma segura.  
- **Comunicação entre processos** → logging em processo separado + exemplo de IPC com `Pipe`.  


## Estrutura do Projeto
projeto_fccpd/
│
├── client.py # Cliente TCP (interativo ou comando único)
├── server.py # Servidor com threads + pool de processos
├── tasks.py # Funções pesadas (primos, fatorial)
├── .gitignore # Arquivos a serem ignorados no Git
└── README.md # Este guia

## Como Rodar
### 1. Iniciar o servidor
No terminal, dentro da pasta `projeto_fccpd`:
```bash
python server.py --host 127.0.0.1 --port 9999
```

### 2. Iniciar o cliente
Abra outro terminal e execute:
```bash
python client.py --interactive --host 127.0.0.1 --port 9999
```

