from abc import ABC, abstractmethod
from rich.console import Console
from rich.panel import Panel
import os

# fala do Gustavo sobre Observer ou Observação.

class Observer(ABC):
    @abstractmethod
    def update(self,update):
        pass

class ClienteObserver(Observer):
    def __init__(self, nome):
        self.nome = nome

    def update(self, pacote):
        print(f"[Notificação Cliente {self.nome}] O status do seu pacote mudou para:{pacote.estado.__class__.__name__}")

class SistemaRastreioObserver(Observer):
    def update(self,pacote):
        print(f"[Sistema Rastreio DB] Atualizando rota. Novo status: {pacote.estado.__class__.__name__}")

class Subject(ABC):
    def __init__(self):
        self._observers = []

    def anexar(self, observer: Observer):
        self._observers.append(observer)

    def notificar_todos(self):
        for observer in self._observers:
            observer.update(self)


# fala do Alessandro sobre State ou Estado.

class EstadoCorreio(ABC):
    @abstractmethod
    def avancar(self, pacote):
        pass

class EstadoEnviado(EstadoCorreio):
    def avancar(self, pacote):
        if pacote.anotacao_pacote_foi_razurada:
            print("🚫📦Pacote foi enviado mas não foi inspecionado por causa da anotação razurada do pacote.")
        else:
            print("✅📦Pacote foi enviado para inspeção com sucesso, não possui nenhuma violação na anotação")
            pacote.estado = EstadoInspecionado()

class EstadoInspecionado(EstadoCorreio):
    def avancar(self, pacote):
        if pacote.o_pacote_foi_danificado:
            print("🚫📦Pacote danificado e a entrega foi bloqueada.")
        elif not pacote.foi_pago_os_impostos:
            print("🚫📦Pacote bloqueado pela alfandega, requer pagamento dos impostos para desbloquear o pacote.")
        else:
            print("✅📦Os impostos pagos e pacote não violado com sucesso, aguarde a entrega.")
            pacote.estado = EstadoEntregue()


class EstadoEntregue(EstadoCorreio):
    def avancar(self, pacote):
        print("✅📦Pacote entregue com sucesso.")

class Pacote(Subject):
    def __init__(self):
        super().__init__()
        self.estado = EstadoEnviado()
        self.o_pacote_foi_danificado = False
        self.anotacao_pacote_foi_razurada = False
        self.foi_pago_os_impostos = True

    @property
    def estado(self):
      return self._estado

    @estado.setter
    def estado(self, novo_estado):
      self._estado = novo_estado
      self.notificar_todos()

    def processar_estados(self):
        self.estado.avancar(self)

if __name__ == "__main__":
    console = Console()
    while True:
        console.print(Panel.fit("[bold blue]📦 Sistema de Correios(GOF)[/bold blue]", border_style="blue"))
        menu = """
            1. Demonstração de state(Estados manuais)
            2. Demonstração de Observer(Notificações automáticas)
            3. Finalizar
        """
        print(menu)
        opcao = input("Opção: ")

        if str(opcao).isdigit() and not str(opcao).isspace() and str(opcao) != "":
            opcao = int(opcao)

            if opcao == 1:
                meu_pacote = Pacote()

                temp = input("A anotação do pacote foi rasurada? (Y/N): ")
                meu_pacote.anotacao_pacote_foi_razurada = temp.upper() in ["Y", "YES", "S", "SIM"]

                temp = input("O pacote foi danificado? (Y/N): ")
                meu_pacote.o_pacote_foi_danificado = temp.upper() in ["Y", "YES", "S", "SIM"]

                temp = input("Foi pago os impostos? (Y/N): ")
                meu_pacote.foi_pago_os_impostos = temp.upper() in ["Y", "YES", "S", "SIM"]

                print("\n[Iniciando Processamento...]")
                meu_pacote.processar_estados()
                if isinstance(meu_pacote.estado, EstadoInspecionado):
                    meu_pacote.processar_estados()
                if isinstance(meu_pacote.estado, EstadoEntregue):
                    meu_pacote.processar_estados()

            elif opcao == 2:
              console.print("\n[bold magenta]--- testando Observer ---[/bold magenta]")
              pacote_rastreado = Pacote()

              cliente_obs = ClienteObserver("Gustavo")
              sistema_obs = SistemaRastreioObserver()

              pacote_rastreado.anexar(cliente_obs)
              pacote_rastreado.anexar(sistema_obs)

              print("1. Processando o envio inicial...")
              pacote_rastreado.processar_estados()

              print("\n2. Processando a inspeção...")
              pacote_rastreado.processar_estados()

            elif opcao == 3:
                console.print("[bold cyan]Fim do Programa[/bold cyan]")
                break
            else:
                console.print("[bold red]Opção inválida. Escolha 1, 2 ou 3.[/bold red]")
        else:
            console.print("[bold red] Entrada Inválida. Digite um número.[/bold red]")



