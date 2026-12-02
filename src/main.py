from core.expressions import (Var, IntConst, Add, MulConst,
Eq, Lt, Le, Gt, Ge, Divides, And, Or, Not, Exists, ForAll)
from core.pretty_printer import pretty_print
from core.pretty_printer import pretty_print_atomicformula, pretty_print_logical, pretty_print_quantified, pretty_print_logical_or_atomic, pretty_print_formula
from core.ast_validation import validate_term_recursive
from core.parser import Parser
from core.lexer import tokenize
from core.pretty_printer import pretty_print, pretty_print_atomicformula,pretty_print_formula


"""
Main demonstration program for the Presburger Arithmetic project.

This program demonstrates the implemented common infrastructure:
1. Lexical analysis
2. Parsing and AST construction
3. Pretty printing
4. Recursive AST validation
5. Variable analysis
6. Evaluation of a quantifier-free formula

Substitution and quantifier-elimination algorithms are not included
in this demonstration yet.
"""

from core.lexer import tokenize
from core.parser import Parser
from core.pretty_printer import pretty_print_formula

from core.ast_validation import validate_formula_recursive

from core.variable_analysis import (
    get_variables,
    get_free_variables,
    get_bound_variables
)

from core.evaluator import evaluate_formula


# ---------------------------------------------------------
# Helper function for displaying demonstration sections
# ---------------------------------------------------------

def print_section(title):
    """Display a consistent heading for each implementation phase."""

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ---------------------------------------------------------
# Main demonstration program
# ---------------------------------------------------------

def main():
    """Run the implemented Presburger arithmetic components."""

    # Temporary benchmark formula used for the demonstration.
    formula = (
        "EXISTS x: (2*x + y < 20) AND (3 | (x + y))"
    )

    print_section("PRESBURGER ARITHMETIC IMPLEMENTATION")

    print("\nINPUT FORMULA:")
    print(formula)

    # -----------------------------------------------------
    # PHASE 1: LEXICAL ANALYSIS
    # -----------------------------------------------------

    print_section("PHASE 1: LEXER")

    tokens = tokenize(formula)

    print("Generated tokens:")
    for token in tokens:
        print(token)

    # -----------------------------------------------------
    # PHASE 2: PARSING AND AST CONSTRUCTION
    # -----------------------------------------------------

    print_section("PHASE 2: PARSER")

    parser = Parser(tokens)
    ast = parser.parse_formula()

    print("AST successfully constructed.")
    print("\nAST structure:")
    print(ast)

    # -----------------------------------------------------
    # PHASE 3: PRETTY PRINTING
    # -----------------------------------------------------

    print_section("PHASE 3: PRETTY PRINTER")

    print("Readable formula:")
    print(pretty_print_formula(ast))

    # -----------------------------------------------------
    # PHASE 4: RECURSIVE AST VALIDATION
    # -----------------------------------------------------

    print_section("PHASE 4: AST VALIDATION")

    validate_formula_recursive(ast)

    print("AST validation successful.")
    print("All supported nodes and their children are valid.")

    # -----------------------------------------------------
    # PHASE 5: VARIABLE ANALYSIS
    # -----------------------------------------------------

    print_section("PHASE 5: VARIABLE ANALYSIS")

    all_variables = get_variables(ast)
    free_variables = get_free_variables(ast)
    bound_variables = get_bound_variables(ast)

    print("All variables:   ", sorted(all_variables))
    print("Free variables:  ", sorted(free_variables))
    print("Bound variables: ", sorted(bound_variables))

    # -----------------------------------------------------
    # PHASE 6: FORMULA EVALUATION
    # -----------------------------------------------------

    print_section("PHASE 6: EVALUATOR")

    # The current evaluator does not evaluate quantified formulas.
    # Therefore, use a separate quantifier-free formula here.

    evaluation_input = "(x + y < 10)"

    print("Evaluation formula:")
    print(evaluation_input)

    evaluation_tokens = tokenize(evaluation_input)
    evaluation_parser = Parser(evaluation_tokens)
    evaluation_ast = evaluation_parser.parse_formula()

    assignment = {
        "x": 2,
        "y": 3
    }

    print("Variable assignment:", assignment)

    result = evaluate_formula(evaluation_ast, assignment)

    print("Evaluation result:", result)

    # -----------------------------------------------------
    # FINAL IMPLEMENTATION SUMMARY
    # -----------------------------------------------------

    print_section("IMPLEMENTATION SUMMARY")

    print("Lexer:              Demonstrated")
    print("Parser:             Demonstrated")
    print("AST construction:   Demonstrated")
    print("Pretty printer:     Demonstrated")
    print("AST validation:     Demonstrated")
    print("Variable analysis:  Demonstrated")
    print("Evaluator:          Demonstrated")

    print("\nSubstitution:       Currently in progress")
    print("Cooper's algorithm: Not started")

    print("\nDemonstration completed successfully.")


# ---------------------------------------------------------
# Program entry point
# ---------------------------------------------------------

if __name__ == "__main__":
    main()

# formula =  "3 | (x + 2)"

# formula =  "((x < 10) AND (y > 5)) OR (3 | x)"
# formula = "EXISTS x: FORALL y: EXISTS z: (((2*x + 3*y) < z) AND (5 | (x + y + z)))"
# formula = "2x + 3*y - 5 = 10"
# formula = "2*x + 3*(y + 5) - 7 = 10"
# formula = "-2x + 5 = 10"
# formula = "(2*x + 3*y) < z"
# formula = "(x < 10 AND y > 5)"
# formula = "(x + 1) + 2 < 10"
# formula = "((2*x + 3*y) < z) AND (5 | (x+y))"
# formula = "NOT (x < 10) OR y > 5 AND z = 3"
# formula = "EXISTS x: FORALL y: (2*x + 3*y < 10) AND (5 | (x+y))"
# formula = "EXISTS x: NOT (5 | (x + 2)) AND x >= 0"
# formula = "FORALL x: EXISTS y: FORALL z: (x + y <= z) OR NOT (3 | (x + z))"
# tokens = tokenize(formula)

# parser = Parser(tokens)
# result = parser.parse_formula()
# result = parser.parse_expression()
# result = parser.parse_product()
# result = parser.parse_expression()

# result = parser.parse_atom()
# print("Original formula:", formula)
# print("AST:", result)
# print("Pretty printed:", pretty_print_formula(result))

# formula ="EXISTS x: 2*x + 15"
# tokens = tokenize(formula)
# parser = Parser(tokens)

# print("current tokken:", parser.peek())
# print("consumed token", parser.advance())
# print("next token:", parser.peek())
# print("Expected token:", parser.expect("VARIABLE"))


# tokens = Token("Integer","25",0)
# print(tokens)
# print(tokens.type)
# print(tokens.value)
# print(tokens.position)


# from core.lexer import tokenize
# formula = "13 ∤ (x + 5)"
# # formula = "13 | (x + 5)"
# # formula = "2x + 15"
# # formula = "EXISTS x: (2*x + 15 <= 100) AND (3 | (x + 1))"

# tokens = tokenize(formula)

# for token in tokens:
#     print(token)












# x = Var("x")
# y = Var("y")

# formula = Exists(
#     "x",
#     ForAll(
#         "y",
#         And(
#             Lt(
#                 Add(
#                     MulConst(2, x),
#                     MulConst(3, y)
#                 ),
#                 IntConst(10)
#             ),
#             Divides(
#                 3,
#                 Add(x, y)
#             )
#         )
#     )
# )

# print(pretty_print_formula(formula))

# # x = Var("x")

# # p = Lt(
# #     Add(
# #         MulConst(2, x),
# #         IntConst(1)
# #     ),
# #     IntConst(8)
# # )

# q = Divides(3, Add(x, IntConst(1)))

# combined = And(p, q)

# formula1 = Exists("x", combined)
# formula2 = ForAll("x", combined)

# print(pretty_print_quantified(formula1))
# print(pretty_print_quantified(formula2))
# x=Var("x")
# # Atomic formulas
# p = Lt(x, IntConst(5))
# q = Divides(3, x)
# r = Ge(x, IntConst(10))

# formula = Not(p)
# formula2 = And(q, r)
# formula3 = Or(formula, formula2)
# formula4 = Not(formula3)
# formula5 = And(formula4, p)
# formula6 = Or(formula5, q)
# formula7 = Not(formula6)
# formula8 = And(formula7, r)
# formula9 = Or(formula8, p)
# formula10 = Not(formula9)
# #display
# tests =[
#     formula,formula2,formula3,formula4,formula5,formula6,formula7,formula8,formula9,formula10
# ]

# for i, item in enumerate(tests, start=1):
#     print(f"Test {i}: {pretty_print_logical(item)}")

# Second condition: 3 | (x + 1)
# condition2 = Divides(
#     3,
#     Add(x, IntConst(1))
# )

# # Combine both conditions using AND
# combined = And(condition1, condition2)

# # Add existential quantifier
# formula = Exists("x", combined)

# print(formula)
