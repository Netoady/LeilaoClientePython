import time

class Menu_cliente:

    def __init__(self, socket_cliente, ativo, delay_r: float = 0.15):
        self.socket_cliente = socket_cliente
        self.ativo = ativo
        self.delay_r = delay_r

    def Menu(self):
        print("\n Leilão Menu:", flush = True)
        print("1. Cadastra Item (CADASTRAR|Nome|Valor Inicial|Valor Alvo)", flush = True)
        print("2. Listar Itens (Listar)", flush = True)
        print("3. Dar Lance (lance|Id Item|Valor do Lance)", flush = True)
        print("0/ SAIR - Sair do LEILÃO", flush = True)
        print("=================================", flush = True)

    def Enviar_mensagem(self, comando: str):
        try:
            
            mensagem = f"{comando}\n".encode("utf-8")
            self.socket_cliente.sendall(mensagem)
        except OSError as e:
            print(f"Falha ao enviar o comando '{comando}': {e}", flush = True)
            self.ativo.clear()

    def Ler_mensagem(self, prompt: str):
        if not self.ativo.is_set():
            return None
        try:
            return input (prompt).strip()
        except (EOFError, KeyboardInterrupt):
            self.Enviar_mensagem("SAIR")
            self.ativo.clear()
            return None


    def Cadastrar(self):
        nome = self.Ler_mensagem("Digite o nome do item:")
        if nome is None:
            return
        valor_inicial = self.Ler_mensagem("Digite o valor inicial do item:")
        if valor_inicial is None:
            return
        valor_alvo = self.Ler_mensagem("Digite o valor alvo do item:")
        if valor_alvo is None:
            return

        self.Enviar_mensagem(f"1|{nome}|{valor_inicial}|{valor_alvo}")

    def Dar_lance(self):
        id_item = self.Ler_mensagem("Digite o Id do Item:")
        if id_item is None:
            return
        valor_lance = self.Ler_mensagem("Digite o valor do lance:")
        if valor_lance is None:
            return

        self.Enviar_mensagem(f"3|{id_item}|{valor_lance}")

    def Iniciar(self):
        Menu = True
        while self.ativo.is_set():
            if Menu:
             self.Menu()
            Menu = False

            try:
                entrada = input ("ESCOLHA UMA OPÇÃO:").strip()
            except (EOFError, KeyboardInterrupt):
                self.Enviar_mensagem("SAIR")
                self.ativo.clear()
                break

            if not entrada:
                Menu = True
                continue

            if entrada == "0" or entrada.upper() == "SAIR":
                self.Enviar_mensagem("SAIR")
                self.ativo.clear()
                print("SAINDO DO LEILÃO", flush =True)
                break

            Enviar_mensagem = False

            if entrada == "1":
                self.Cadastrar()
                Enviar_mensagem = True

            elif entrada == "2":
                self.Enviar_mensagem("2")
                Enviar_mensagem = True

            elif entrada == "3":
                self.Dar_lance()
                Enviar_mensagem = True
            else:
                print("Comando Invalido Digite Novamente.", flush = True)

            if Enviar_mensagem and self .ativo.is_set():
                time.sleep(self.delay_r)
                Menu = True

