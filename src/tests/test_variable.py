from data.formulas import FORMULAS
from core.lexer import tokenize
from core.parser import Parser
from core.variable_analysis import get_variables, get_free_variables, get_bound_variables

def parse_formula(text):
    tokens = tokenize(text)
    parser = Parser(tokens)
    return parser.parse_formula()


def test_get_variables():
    for formula_id, formula_text in FORMULAS.items():
        ast = parse_formula(formula_text)

        variables = get_variables(ast)

        print(f"{formula_id}: {variables}")

        assert isinstance(variables, set)

def test_get_free_variables():
     
     for formula_id, formula_text in FORMULAS.items():
        ast = parse_formula(formula_text)

        variables = get_free_variables(ast)

        print(f"{formula_id}: {variables}")

        assert isinstance(variables, set)

def test_get_bound_variables():
     
     for formula_id, formula_text in FORMULAS.items():
        ast = parse_formula(formula_text)

        variables = get_bound_variables(ast)

        print(f"{formula_id}: {variables}")

        assert isinstance(variables, set)
