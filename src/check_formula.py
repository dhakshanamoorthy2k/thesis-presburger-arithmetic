from data.formulas import FORMULAS
from core.lexer import tokenize
from core.parser import Parser
from core.pretty_printer import pretty_print_formula

for formula_id, formula_text in FORMULAS.items():

    print(f"\n{'=' * 50}")
    print(f"Formula: {formula_id}")
    print(f"Input: {formula_text}")

    # Step 1: Convert the input string into tokens
    tokens = tokenize(formula_text)

    # Step 2: Parse the tokens and construct the AST
    parser = Parser(tokens)
    ast = parser.parse_formula()

    # Step 3: Display the AST
    print("\nAST:")
    print(ast)

    # Step 4: Display the formula reconstructed from the AST
    print("\nPretty-printed formula:")
    print(pretty_print_formula(ast))
