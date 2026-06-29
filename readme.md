📦 Sistema de Correios - Padrões de Projeto GoF (State & Observer)
📋 Sobre o Projeto
Este projeto foi desenvolvido como um trabalho prático para o curso superior de Análise e Desenvolvimento de Sistemas. O objetivo principal é demonstrar, de forma clara, didática e comparativa, a aplicação prática de padrões de projeto (Design Patterns) do ecossistema GoF (Gang of Four).

A aplicação simula o fluxo de triagem, inspeção e entrega de um pacote postal, utilizando uma abordagem arquitetural reativa e modularizada através da combinação de dois padrões comportamentais:

State: Para gerir os estados do pacote e as suas regras de transição.

Observer: Para desacoplar e automatizar o sistema de notificações de mudanças de estado.

⚙️ Arquitetura e Estrutura do Código
O projeto está dividido em duas abordagens para evidenciar os benefícios da refatoração e do uso de boas práticas de engenharia de software:

codeco_sem_aplicacao.py: Uma solução direta (anti-padrão) onde toda a lógica de negócio, controlo de estados e notificações estão fortemente acoplados dentro de uma única classe utilizando estruturas condicionais complexas (if/elif).

codeco_aplicacao.py: A solução refatorada utilizando as interfaces abstratas do Python (abc) para isolar as responsabilidades de estado e implementar o padrão de observação distribuída.

🔄 Estados e Identificadores Implementados
Conforme as regras de negócio estabelecidas para o fluxo postal, o sistema rastreia e valida o pacote através de:

Estados do Ciclo de Vida:

Enviado: O pacote entra no sistema e aguarda triagem inicial.

Inspecionado: O pacote passa pela alfândega e verificações de integridade.

Entregue: O destino final é alcançado com sucesso.

Variáveis de Identificação e Validação:

anotacao_pacote_foi_razurada: Bloqueia o avanço se a etiqueta estiver ilegível na triagem.

o_pacote_foi_danificado: Impede a entrega caso o produto sofra avarias.

foi_pago_os_impostos: Retém o pacote na alfândega até a quitação de taxas pendentes.

🧩 Detalhamento dos Padrões Escolhidos
1. Padrão State (Comportamental)
O padrão State permite que um objeto altere o seu comportamento quando o seu estado interno muda. No código refatorado, a lógica de transição foi movida da classe principal Pacote para classes específicas que estendem EstadoCorreio (EstadoEnviado, EstadoInspecionado, EstadoEntregue).

Pontos Fortes:

Princípio de Responsabilidade Única (SRP): Cada estado encapsula as suas próprias regras de validação (ex: validação de impostos dentro do estado de inspeção).

Princípio Aberto/Fechado (OCP): É possível introduzir novos estados (ex: EstadoExtraviado) sem modificar as classes de estados existentes ou o fluxo do pacote principal.

Eliminação de Código Morto/Complexo: Remove blocos gigantescos de if/elif que dificultam a leitura e a manutenção.

Pontos Fracos:

Aumento no Número de Classes: Pode gerar uma complexidade desnecessária (overengineering) caso o sistema possua poucos estados ou regras de transição que nunca mudam.

2. Padrão Observer (Comportamental)
O padrão Observer define uma dependência um-para-muitos entre objetos, de modo que quando um objeto muda de estado, todos os seus dependentes são notificados automaticamente. No projeto, a classe Pacote atua como o Subject (Sujeito), enquanto o ClienteObserver e o SistemaRastreioObserver monitorizam as atualizações de forma reativa.

Pontos Fortes:

Baixo Acoplamento: O Pacote não precisa de conhecer os detalhes de implementação de quem o está a observar; ele apenas emite um sinal geral de atualização.

Extensibilidade Espetacular: Se for necessário adicionar novos tipos de notificações no futuro (como um NotificadorSMSObserver), basta criar a nova classe e anexá-la ao fluxo em tempo de execução.

Pontos Fracos:

Ordem de Execução Imprevisível: Os observadores são notificados em cadeia, e o sistema não garante qual deles processará a informação primeiro.

Risco de Vazamento de Memória: Se os observadores não forem removidos corretamente após o uso em aplicações de grande escala, podem reter referências desnecessárias na memória.

👥 Conclusões do Grupo
O desenvolvimento deste projeto demonstrou de forma prática e mensurável o valor dos padrões de projeto na construção de sistemas escaláveis e de fácil manutenção.

A solução inicial (Sem Padrão) evidenciou os problemas crónicos do código fortemente acoplado: qualquer alteração numa regra de validação exigia a modificação direta do núcleo da classe, aumentando o risco de introdução de bugs.

Ao aplicarmos a arquitetura combinada State e Observer, o software passou a comportar-se de forma modular e inteligente. O padrão State limpou a lógica sequencial de tratamento logístico, delegando a responsabilidade para quem de direito, enquanto o Observer estabeleceu uma comunicação limpa e assíncrona entre o domínio do negócio e as interfaces de saída (notificação ao cliente e logs do banco de dados). Esta separação estrita de conceitos prepara a aplicação para evoluções futuras com total segurança e facilidade de testes unitários.

🚀 Como Executar o Projeto
Pré-requisitos
O menu interativo da aplicação utiliza a biblioteca rich para renderizar painéis formatados diretamente no terminal de comandos.

Instale a dependência utilizando o gerenciador de pacotes pip:

pip install rich

Executando a Aplicação com Padrão
Para iniciar o menu e testar o funcionamento dinâmico dos estados e as notificações automáticas dos observadores, execute:

python codeco_aplicacao.py

Executando o Script de Comparação (Sem Padrão)
Para visualizar o comportamento estático e acoplado da estrutura antiga de controlo, execute:

python codeco_sem_aplicacao.py

Trabalho prático desenvolvido para avaliação académica na instituição UniSenac.
