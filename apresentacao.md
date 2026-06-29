"Olá a todos, meu nome é Gustavo. Neste trabalho, eu e o Alessandro simulamos um sistema de correios para demonstrar a aplicação prática dos padrões GoF.

Vou começar mostrando como esse problema seria resolvido de forma tradicional, sem a aplicação de padrões de projeto. No nosso arquivo codeco_sem_aplicacao.py, criamos a classe PacoteSemPadrao. O grande problema dessa abordagem é que ela viola os princípios SOLID, especificamente o Princípio do Aberto/Fechado.

Notem que toda a lógica de negócio e as regras da alfândega (como verificar se a anotação foi rasurada, se o pacote foi danificado ou se os impostos foram pagos) estão concentradas dentro de um único método chamado atualizar_status através de uma corrente enorme de if e elif.

Isso gera um alto acoplamento. Se amanhã os Correios criarem uma nova regra de triagem ou um novo status de entrega, nós teríamos que abrir essa classe e modificar essa estrutura de ifs, correndo um grande risco de quebrar o que já está funcionando."

2. Apresentando o Padrão Observer (A Solução para Notificações)
Aqui você mostra como resolveu a parte de avisos automáticos de forma elegante.

Sugestão de Fala:

"Para resolver essa bagunça e criar uma arquitetura limpa, nós dividimos o problema. O Alessandro vai focar na máquina de estados, e eu fiquei responsável por resolver como o sistema avisa as partes interessadas de que o status do pacote mudou. Para isso, apliquei o padrão Observer.

No nosso código refatorado, o nosso pacote de correio age como o Subject (o sujeito que está sendo observado). Ele tem uma lista de observadores, mas não sabe quem eles são de fato, garantindo um baixo acoplamento.

Nós criamos duas classes que herdam da interface Observer: o ClienteObserver e o SistemaRastreioObserver. Assim que o pacote avança de 'Enviado' para 'Inspecionado', por exemplo, o método notificar_todos() é disparado. Imediatamente, o cliente recebe um aviso no celular e o banco de dados de rastreio atualiza a rota automaticamente.

O maior ponto forte dessa minha parte é a escalabilidade: se amanhã precisarmos avisar a transportadora via SMS, basta criar um novo Observer e anexar ao pacote, sem alterar absolutamente nenhuma linha de código da classe principal."

3. Passando a bola
Sugestão de Fala:

"Agora que vocês entenderam como as notificações funcionam de forma reativa, o Alessandro vai explicar como nós resolvemos aquela 'teia de ifs' usando o padrão State para gerenciar o comportamento do pacote em cada fase da logística."
