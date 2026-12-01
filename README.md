# Sistema de Pedidos: Lanchonete

Desafio de faculdade sobre **threads e comunicação entre processos** em Python. Uma thread "cliente" gera pedidos e uma thread "cozinha" prepara cada um deles, as duas conectadas por uma fila thread-safe.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Threads](https://img.shields.io/badge/threading-produtor%2Fconsumidor-555?style=flat-square)

## Como funciona

- **Cliente (produtor):** cria pelo menos 5 pedidos aleatórios do cardápio e coloca cada um em `queue.Queue`.
- **Cozinha (consumidor):** retira os pedidos da fila, simula o tempo de preparo e marca cada um como concluído.
- **Encerramento:** quando todos os pedidos são processados (`queue.join()`), o programa envia um sinal de parada (`None`) e a cozinha encerra.

## Como executar

```bash
python SistemaDePedidos.py
```

Exemplo de saída:

```
[CLIENTE] pedido criado: Pedido #1 - X-Burger
[COZINHA] preparando Pedido #1 - X-Burger...
[COZINHA] pedido preparado: Pedido #1 - X-Burger
```
