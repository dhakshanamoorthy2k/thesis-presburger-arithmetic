
import pytest

from core.expressions import (
    Var,
    IntConst,
    Add,
    Sub,
    Eq,
    MulConst,
    Lt,
    Divides,
    Not,
    And,
    Or,
    Exists,
    ForAll
)

from core.ast_validation import (
    validate_term,
    validate_formula,
    validate_term_recursive,
    validate_formula_recursive
)


# Test that valid arithmetic terms are accepted.
def test_validate_term():
    validate_term(Var("x"))
    validate_term(IntConst(5))
    validate_term(Add(Var("x"), IntConst(5)))


# Test that valid logical formulas are accepted.
def test_validate_formula():
    validate_formula(
        Eq(Var("x"), IntConst(5))
    )


# Test that a formula is rejected as an arithmetic term.
def test_invalid_term():
    with pytest.raises(TypeError):
        validate_term(
            Eq(Var("x"), IntConst(5))
        )


# Test that an arithmetic term is rejected as a formula.
def test_invalid_formula():
    with pytest.raises(TypeError):
        validate_formula(Var("x"))


# Test that a valid nested arithmetic expression is accepted.
def test_validate_term_recursive():
    expression = Add(
        MulConst(2, Var("x")),
        Sub(Var("y"), IntConst(5))
    )

    validate_term_recursive(expression)


# Test that an invalid child inside an arithmetic expression is rejected.
def test_invalid_term_child():
    invalid_expression = Add(
        Var("x"),
        None
    )

    with pytest.raises(TypeError):
        validate_term_recursive(invalid_expression)


# Test that a valid atomic comparison is accepted.
def test_validate_atomic_formula():
    formula = Lt(
        Add(Var("x"), IntConst(2)),
        IntConst(10)
    )

    validate_formula_recursive(formula)


# Test that a valid nested logical formula is accepted.
def test_validate_nested_formula():
    formula = Exists(
        "x",
        And(
            Lt(Add(Var("x"), IntConst(2)), IntConst(10)),
            Divides(3, Var("x"))
        )
    )

    validate_formula_recursive(formula)


# Test that nested quantifiers are accepted.
def test_validate_nested_quantifiers():
    formula = Exists(
        "x",
        ForAll(
            "y",
            Or(
                Lt(Var("x"), Var("y")),
                Not(Divides(2, Var("y")))
            )
        )
    )

    validate_formula_recursive(formula)


# Test that an invalid arithmetic term inside a formula is rejected.
def test_validate_invalid_term_inside_formula():
    formula = Eq(Var("x"), None)

    with pytest.raises(TypeError):
        validate_formula_recursive(formula)


# Test that an empty quantified variable is rejected.
def test_validate_empty_quantified_variable():
    formula = Exists("", Eq(Var("x"), IntConst(5)))

    with pytest.raises(ValueError):
        validate_formula_recursive(formula)


# Test that Divides rejects a zero divisor during construction.
def test_validate_invalid_divisor():
    with pytest.raises(ValueError):
        Divides(0, Var("x"))
