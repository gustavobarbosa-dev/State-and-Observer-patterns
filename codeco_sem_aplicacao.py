class PacoteSemPadrao:
    def __init__(self, cliente_email):
        self.estado = "Enviado"
        self.cliente_email = cliente_email

    def atualizar_status(self, o_pacote_foi_danificado=False,
                         anotacao_pacote_foi_razurada=False,
                         foi_pago_os_impostos=False):

        if self.estado == "Enviado":
            if o_pacote_foi_danificado or anotacao_pacote_foi_razurada:
                print(f"Erro: Pacote retido na triagem. Danificado: {o_pacote_foi_danificado}, Rasurado: {anotacao_pacote_foi_razurada}")
            elif not foi_pago_os_impostos:
                print("Aguardando pagamento de impostos para inspeção.")
            else:
                self.estado = "Inspecionado"
                self.notificar_cliente("Seu pacote foi inspecionado e liberado!")

        elif self.estado == "Inspecionado":
            self.estado = "Entregue"
            self.notificar_cliente("Seu pacote foi entregue com sucesso!")

        elif self.estado == "Entregue":
            print("O pacote já foi entregue, nenhuma ação possível.")

    def notificar_cliente(self, mensagem):
        print(f"[Email para {self.cliente_email}] Status do Pacote: {self.estado} - {mensagem}")

pacote_ruim = PacoteSemPadrao("cliente@email.com")
pacote_ruim.atualizar_status(foi_pago_os_impostos=True)
pacote_ruim.atualizar_status()

