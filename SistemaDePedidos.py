# Arthur Ferreira da SilvaMateus - Matrícula: 17788493775
# Desafio - Sistema de Pedidos - Lanchonete

import threading
import queue
import time
import random

# Fila thread-safe para comunicação entre cliente e cozinha
fila_pedidos = queue.Queue()

def cliente():
    """
    Thread cliente: responsável por gerar pedidos e adicionar na fila
    """
    # Gera no mínimo 5 pedidos conforme requisito
    pedidos_cardapio = ["X-Burger", "X-Salada", "Hot Dog", "Batata Frita", "Refrigerante"]
    
    for i in range(1, 6):
        # Cria pedido
        item = random.choice(pedidos_cardapio)
        pedido = f"Pedido #{i} - {item}"
        
        # Adiciona na fila (operação thread-safe do Queue)
        fila_pedidos.put(pedido)
        
        # Exibe conforme requisito
        print(f"[CLIENTE] pedido criado: {pedido}")
        
        # Simula tempo entre pedidos
        time.sleep(random.uniform(0.5, 1.5))
    
    print("[CLIENTE] Todos os pedidos foram enviados!")

def cozinha():
    """
    Thread cozinha: responsável por retirar pedidos da fila e processar
    """
    while True:
        # Retira pedido da fila (bloqueia se fila vazia)
        pedido = fila_pedidos.get()
        
        # Verifica sinal de parada
        if pedido is None:
            fila_pedidos.task_done()
            break
        
        # Processa o pedido
        print(f"[COZINHA] preparando {pedido}...")
        
        # Simula tempo de preparo
        time.sleep(random.uniform(1, 2))
        
        # Exibe conforme requisito
        print(f"[COZINHA] pedido preparado: {pedido}")
        
        # Marca tarefa como concluída
        fila_pedidos.task_done()

# Programa principal
if __name__ == "__main__":
    print("=== LANCHONETE ABERTA ===\n")
    
    # Cria as threads
    thread_cliente = threading.Thread(target=cliente, name="Cliente")
    thread_cozinha = threading.Thread(target=cozinha, name="Cozinha")
    
    # Inicia as threads
    thread_cozinha.start()
    thread_cliente.start()
    
    # Aguarda cliente terminar de gerar pedidos
    thread_cliente.join()
    
    # Aguarda todos os pedidos serem processados
    fila_pedidos.join()
    
    # Envia sinal de parada para cozinha
    fila_pedidos.put(None)
    
    # Aguarda cozinha finalizar
    thread_cozinha.join()
    
    print("\n=== LANCHONETE FECHADA - Todos os pedidos entregues ===")
