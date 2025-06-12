import unittest
from irpf import IRPF

class TestIRPF(unittest.TestCase):
    def setUp(self):
        self.irpf = IRPF()
           
    def test_cadastrar_um_rendimento(self):
        # - Testa o cadastro de um único rendimento.
        self.irpf.cadastrar_rendimento("Salário", 5000.0)
        self.assertEqual(5000.0, self.irpf.get_total_rendimentos())

    def test_cadastrar_dois_rendimentos(self):
        # - Testa o cadastro de múltiplos rendimentos.
        self.irpf.cadastrar_rendimento("Salário", 5000.0)
        self.irpf.cadastrar_rendimento("Aluguel", 1000.0)
        self.assertEqual(6000.0, self.irpf.get_total_rendimentos())

    def test_cadastrar_tres_rendimentos(self):
        # - Testa o cadastro de três rendimentos
        self.irpf.cadastrar_rendimento("Salário", 5000.0)
        self.irpf.cadastrar_rendimento("Aluguel", 1000.0)
        self.irpf.cadastrar_rendimento("Dividendos", 500.0)
        self.assertEqual(6500.0, self.irpf.get_total_rendimentos())

    # --- Testes para Deduções ---
    def test_cadastrar_um_dependente(self):
        # - Teste para dedução de um único dependente."""
        self.irpf.cadastrar_dependente("João", "20/03/1990")
        self.assertAlmostEqual(189.59, self.irpf.get_total_deducoes_dependentes())

    def test_cadastrar_dois_dependentes(self):
        # - Teste para a dedução de dois dependentes.
        self.irpf.cadastrar_dependente("João", "20/03/1990")
        self.irpf.cadastrar_dependente("Maria", "15/07/1992")
        self.assertAlmostEqual(379.18, self.irpf.get_total_deducoes_dependentes())
    
    def test_cadastrar_tres_dependentes(self):
        # - Teste de dedução para três (triangulação).
        self.irpf.cadastrar_dependente("João", "20/03/1990")
        self.irpf.cadastrar_dependente("Maria", "15/07/1992")
        self.irpf.cadastrar_dependente("José", "01/01/2000")
        self.assertAlmostEqual(568.77, self.irpf.get_total_deducoes_dependentes())

if __name__ == '__main__':
    unittest.main()
