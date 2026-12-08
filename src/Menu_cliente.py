

class Menu_cliente:

    def __init__(self, socket_cliente, ativo):
        self.socket_cliente = socket_cliente
        self.ativo = ativo

    def Menu(self):
        print("\n Leilão Menu:")
        print("1. Cadastra Item (CADASTRAR|Nome|Valor Inicial|Valor Alvo)")
        print("2. Listar Itens (Listar)")
        print("3. Dar Lance (lance|Id Item|Valor do Lance)")
        print("0/ SAIR - Sair do LEILÃO")
        print("=================================")

    def Enviar_mensagem(self, comando: str):
        try:
            
            mensagem = f"{comando}\n".encode("utf-8")
            self.socket_cliente.sendall(mensagem)
        except OSError as e:
            print(f"Falha ao enviar o comando '{comando}': {e}")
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
        while self.ativo.is_set():
            self.Menu()
            try:
                entrada = input ("ESCOLHA UMA OPÇÃO:").strip()
            except (EOFError, KeyboardInterrupt):
                self.Enviar_mensagem("SAIR")
                self.ativo.clear()
                break

            if not entrada:
                continue

            if entrada == "0" or entrada.upper() == "SAIR":
                self.Enviar_mensagem("SAIR")
                self.ativo.clear()
                print("SAINDO DO LEILÃO")
                break

            if entrada == "1":
                self.Cadastrar()

            elif entrada == "2":
                self.Enviar_mensagem("2")

            elif entrada == "3":
                self.Dar_lance()
            else:
                print("Comando Invalido Digite Novamente.")

