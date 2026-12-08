import threading

class Ouvir_Serve(threading.Thread):

    def __init__(self, arquivo_socket, ativo: threading.Event):
        super().__init__(daemon=True)
        self.arquivo_socket = arquivo_socket
        self.ativo = ativo

    def run(self):
        try:
            while self.ativo.is_set():
                linha = self.arquivo_socket.readline()
                if not linha:
                    break
                print(f"\n{linha.rstrip()}")
        except OSError:
            pass
        finally:
            self.ativo.clear()
