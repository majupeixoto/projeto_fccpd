# Projeto FCCPD – Arquitetura Distribuída com Concorrência e Paralelismo

Este projeto implementa um **servidor distribuído** em Python que aceita múltiplos clientes via **socket TCP**.

Ele demonstra o uso de:
- **Threads** → para tratar várias conexões simultâneas.  
- **Processos (paralelismo)** → para cálculos pesados em múltiplos núcleos.  
- **Sincronização** → controle de estatísticas de forma segura.  
- **Comunicação entre processos** → logging em processo separado + exemplo de IPC com `Pipe`.  

## Objetivo

Desenvolver uma solução prática que utilize arquitetura distribuída, aplicando os conceitos estudados sobre **sistemas distribuídos, concorrência e paralelismo**.

## Estrutura do Projeto

* 📁 **projeto_fccpd/**
  * 📄 `client.py` → Cliente TCP interativo.
  * 📄 `server.py` → Servidor principal com threads + multiprocessos.
  * 📄 `tasks.py` → Funções pesadas executadas em paralelo.
  * 📄 `README.md` → Guia de execução.
  * 📁 **docs/** → Relatório em PDF.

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

## Comandos Disponíveis

* `PRIME n` → Lista todos os primos até `n`.
* `FACT n` → Calcula o fatorial de `n`.
* `FIB n` → Retorna o n-ésimo número de Fibonacci.
* `GCD a b` → Calcula o máximo divisor comum entre `a` e `b`.
* `MODEXP base exp mod` → Calcula `(base^exp) mod mod`.
* `STATS` → Exibe número de requisições processadas pelo servidor.

## Conceitos Aplicados

* **Threads** → Cada cliente conectado roda em uma thread independente.
* **Processos (paralelismo)** → Funções pesadas (`factorial`, `primes`, etc.) são distribuídas em múltiplos núcleos.
* **Sincronização** → Controle seguro das estatísticas (`stats`) com `threading.Lock`.
* **Comunicação entre processos** → Logging em processo separado + demonstração de IPC com `Pipe`.

## Documentação

O artigo explicativo com título, resumo, introdução, metodologia, resultados, conclusão e figuras/diagramas encontra-se na pasta:

📁 `docs/` → `relatorio.pdf`

---

