class IRPF:
    """
    Classe para calcular o Imposto de Renda de Pessoa Física,
    permitindo o cadastro de rendimentos e deduções.
    """

    def __init__(self):
        """
        Construtor que inicializa as listas de rendimentos e dependentes.
        """
        self.rendimentos = []
        self.dependentes = []
        self.contribuicao_previdenciaria = 0.0

    def cadastrar_rendimento(self, nome_rendimento: str, valor: float):
        """Adiciona um novo valor de rendimento."""
        self.rendimentos.append(valor)

    def get_total_rendimentos(self) -> float:
        """Retorna a soma de todos os rendimentos cadastrados."""
        return sum(self.rendimentos)

    def cadastrar_previdencia_oficial(self, valor: float):
        """Define o valor da contribuição para a previdência oficial."""
        self.contribuicao_previdenciaria = valor

    def get_previdencia_oficial(self) -> float:
        """Retorna o valor da contribuição da previdência."""
        return self.contribuicao_previdenciaria

    def cadastrar_dependente(self, nome: str, data_nascimento: str):
        """Adiciona um novo dependente."""
        self.dependentes.append(nome)

    def get_total_deducoes_dependentes(self) -> float:
        """
        Calcula e retorna o valor total da dedução por dependentes.
        O valor da dedução por dependente é fixo em R$ 189,59.
        """
        valor_por_dependente = 189.59
        return len(self.dependentes) * valor_por_dependente