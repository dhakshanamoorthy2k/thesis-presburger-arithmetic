import pytest

def test_invalid_formula():
    formula = "2*x + = 10"
    with pytest.raises(SyntaxError):
        parse_formula(formula)

def test_unclosed_parenthesis():
    formula = "(2*x + 3 < 10"

    with pytest.raises(SyntaxError):
        parse_formula(formula)


from core.lexer import tokenize
from core.parser import Parser
from core.expressions import (
    Var, IntConst, Add, Sub, MulConst,
    Eq, Lt, Le, Gt, Ge, Divides,  And, Or, Not,
    Exists, ForAll
)
# why these imports are necessary in the test_parser.py file is because they provide the necessary classes and functions to perform parsing and tokenization of mathematical expressions.

def parse_formula(formula):
    """converts a formula string into Ast,this avoids same three operation in every test"""
    tokens = tokenize(formula)
    parser = Parser(tokens)
    return parser.parse_formula()

def test_arithmetic_expression():
    formula = "2*x + 3*y - 5 = 10"

    expected = Eq(
        Sub(
            Add(
                MulConst(2, Var("x")),
                MulConst(3, Var("y"))
            ),
            IntConst(5)
        ),
        IntConst(10)
    )
    assert parse_formula(formula) == expected

def test_multiplication_with_parentheses():
    formula = "2*x + 3*(y + 5) - 7 = 10"

    expected = Eq(
        Sub(
            Add(
                MulConst(2, Var("x")),
                MulConst(3, Add(Var("y"), IntConst(5)))
            ),
            IntConst(7)
        ),
        IntConst(10)
    )
    assert parse_formula(formula) == expected

def test_logical_precedence():
    formula = "NOT (x < 10) OR y > 5 AND z = 3"

    expected = Or(
        Not(
            Lt(Var("x"), IntConst(10))
        ),
        And(
            Gt(Var("y"), IntConst(5)),
            Eq(Var("z"), IntConst(3))
        )
    )

    assert parse_formula(formula) == expected

def test_nested_quantifiers():
    formula = "EXISTS x: FORALL y: (x + y < 10) AND (5 | (x+y))"

    expected = Exists(
        "x",
        ForAll(
            "y",
            And(
                Lt(
                    Add(Var("x"), Var("y")),
                    IntConst(10)
                ),
                Divides(
                    5,
                    Add(Var("x"), Var("y"))
                )
            )
        )
    )

    assert parse_formula(formula) == expected

def test_negated_divisibility():
    formula = "EXISTS x: NOT (5 | (x + 2)) AND x >= 0"

    expected = Exists(
        "x",
        And(
            Not(
                Divides(
                    5,
                    Add(Var("x"), IntConst(2))
                )
            ),
            Ge(Var("x"), IntConst(0))
        )
    )

    assert parse_formula(formula) == expected

def test_alternating_quantifiers():
    formula = (
        "FORALL x: EXISTS y: FORALL z: "
        "(x + y <= z) OR NOT (3 | (x + z))"
    )

    expected = ForAll(
        "x",
        Exists(
            "y",
            ForAll(
                "z",
                Or(
                    Le(
                        Add(Var("x"), Var("y")),
                        Var("z")
                    ),
                    Not(
                        Divides(
                            3,
                            Add(Var("x"), Var("z"))
                        )
                    )
                )
            )
        )
    )

    assert parse_formula(formula) == expected

def test_negative_variable():
    formula = parse_formula("-x + 5 = 10")

    expected = Eq(
        Add(
            MulConst(-1, Var("x")),
            IntConst(5)
        ),
        IntConst(10)
    )

    assert formula == expected

def test_positive_variable():
    formula = parse_formula("+x + 5 = 10")

    expected = Eq(
        Add(
            Var("x"),
            IntConst(5)
        ),
        IntConst(10)
    )

    assert formula == expected

def test_negative_parenthesized_expression():
    formula = parse_formula("-(x + 2) = 5")

    expected = Eq(
        MulConst(
            -1,
            Add(Var("x"), IntConst(2))
        ),
        IntConst(5)
    )

    assert formula == expected

def test_negative_coefficient_with_parentheses():
    formula = parse_formula("-3*(x + 1) = 6")

    expected = Eq(
        MulConst(
            -3,
            Add(Var("x"), IntConst(1))
        ),
        IntConst(6)
    )

    assert formula == expected

#nested arithmetic expressions
def test_nested_arithmetic_parentheses():
    formula = parse_formula("2*((x + 3) - (y + 1)) = 10")

    expected = Eq(
        MulConst(
            2,
            Sub(
                Add(Var("x"), IntConst(3)),
                Add(Var("y"), IntConst(1))
            )
        ),
        IntConst(10)
    )

    assert formula == expected

def test_chained_arithmetic_operations():
    formula = parse_formula("2*x + 3*y - 4*z + 7 = 20")

    expected = Eq(
        Add(
            Sub(
                Add(
                    MulConst(2, Var("x")),
                    MulConst(3, Var("y"))
                ),
                MulConst(4, Var("z"))
            ),
            IntConst(7)
        ),
        IntConst(20)
    )

    assert formula == expected

"""logical group with nested parantheses"""

def test_nested_logical_and_arithmetic_parentheses():
    formula = parse_formula(
        "((x + 2) < 10) AND ((y - 3) >= 5)"
    )

    expected = And(
        Lt(
            Add(Var("x"), IntConst(2)),
            IntConst(10)
        ),
        Ge(
            Sub(Var("y"), IntConst(3)),
            IntConst(5)
        )
    )

    assert formula == expected

"""quantifier scope"""

def test_exists_scope_over_conjunction():
    formula = parse_formula(
        "EXISTS x: (x + 2 < 10) AND (3 | x)"
    )

    expected = Exists(
        "x",
        And(
            Lt(
                Add(Var("x"), IntConst(2)),
                IntConst(10)
            ),
            Divides(3, Var("x"))
        )
    )

    assert formula == expected

"""universal quantifier scope"""
def test_forall_scope_over_disjunction():
    formula = parse_formula(
        "FORALL x: (x >= 0) OR (5 | x)"
    )

    expected = ForAll(
        "x",
        Or(
            Ge(Var("x"), IntConst(0)),
            Divides(5, Var("x"))
        )
    )

    assert formula == expected

def test_nested_quantifiers_with_different_scopes():
    formula = parse_formula(
        "(EXISTS x: (FORALL y: (x + y > 0))) AND (3 | x)"
    )

    expected = And(
        Exists(
            "x",
            ForAll(
                "y",
                Gt(
                    Add(Var("x"), Var("y")),
                    IntConst(0)
                )
            )
        ),
        Divides(3, Var("x"))
    )

    assert formula == expected


def test_alternating_quantifiers_with_logical_operators():
    formula = parse_formula(
        "EXISTS x: FORALL y: (x + y > 0) OR (3 | x) AND (y >= 2)"
    )

    expected = Exists(
        "x",
        ForAll(
            "y",
            Or(
                Gt(
                    Add(Var("x"), Var("y")),
                    IntConst(0)
                ),
                And(
                    Divides(3, Var("x")),
                    Ge(Var("y"), IntConst(2))
                )
            )
        )
    )

    assert formula == expected

"""negated comparison inside logical formula"""

def test_negated_comparison_with_divisibility():
    formula = parse_formula(
        "NOT (x + 2 < 10) AND (3 | y)"
    )

    expected = And(
        Not(
            Lt(
                Add(Var("x"), IntConst(2)),
                IntConst(10)
            )
        ),
        Divides(3, Var("y"))
    )

    assert formula == expected

"""negated divisibility inside logical formula"""

def test_negated_divisibility_with_comparison():
    formula = parse_formula(
        "EXISTS x: NOT (5 | (x + 2)) OR (x >= 10)"
    )

    expected = Exists(
        "x",
        Or(
            Not(
                Divides(
                    5,
                    Add(Var("x"), IntConst(2))
                )
            ),
            Ge(Var("x"), IntConst(10))
        )
    )

    assert formula == expected

"""multiple negations"""
def test_multiple_nested_negations():
    formula = parse_formula(
        "NOT (NOT (x < 5) OR (3 | y)) AND (z >= 0)"
    )

    expected = And(
        Not(
            Or(
                Not(
                    Lt(Var("x"), IntConst(5))
                ),
                Divides(3, Var("y"))
            )
        ),
        Ge(Var("z"), IntConst(0))
    )

    assert formula == expected