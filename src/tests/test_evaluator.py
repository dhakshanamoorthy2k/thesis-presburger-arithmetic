
import pytest

from core.expressions import (
    Var,
    IntConst,
    Eq,
    MulConst,
    Sub,
    Add,
    Lt,
    Le,
    Gt,
    Ge,
    Divides,
    And,
    Or,
    Not,
    ForAll,
    Exists
)

from core.evaluator import evaluate_term,evaluate_atomic_formula, evaluate_formula

"""evaluates arithmetic expression"""
# Test evaluation of a variable using its assigned value.
def test_evaluate_variable():
    term = Var("x")
    assignment = {"x": 5}

    assert evaluate_term(term, assignment) == 5


# Test evaluation of an integer constant.
def test_evaluate_integer_constant():
    term = IntConst(10)

    assert evaluate_term(term, {}) == 10


# Test evaluation of addition.
def test_evaluate_addition():
    term = Add(
        Var("x"),
        IntConst(5)
    )

    assignment = {"x": 4}

    assert evaluate_term(term, assignment) == 9


# Test evaluation of subtraction.
def test_evaluate_subtraction():
    term = Sub(
        Var("x"),
        IntConst(3)
    )

    assignment = {"x": 8}

    assert evaluate_term(term, assignment) == 5


# Test evaluation of multiplication by a constant.
def test_evaluate_multiplication():
    term = MulConst(
        3,
        Var("x")
    )

    assignment = {"x": 4}

    assert evaluate_term(term, assignment) == 12


# Test evaluation of a nested arithmetic expression.
def test_evaluate_nested_expression():
    term = Add(
        MulConst(3, Var("x")),
        IntConst(2)
    )

    assignment = {"x": 4}

    assert evaluate_term(term, assignment) == 14


# Test that a missing variable assignment raises an error.
def test_missing_variable():
    term = Var("x")

    with pytest.raises(ValueError):
        evaluate_term(term, {})


# Test that unsupported AST nodes are rejected.
def test_unsupported_term():
    term = Eq(Var("x"), IntConst(5))

    with pytest.raises(TypeError):
        evaluate_term(term, {"x": 5})


"""evaluate for logical formulas comparison and divisibility"""
def test_evaluate_eq():
    formula = Eq(Var("x"), IntConst(5))
    assert evaluate_atomic_formula(formula, {"x": 5}) is True
    assert evaluate_atomic_formula(formula, {"x": 3}) is False


def test_evaluate_lt():
    formula = Lt(Var("x"), IntConst(10))
    assert evaluate_atomic_formula(formula, {"x": 5}) is True
    assert evaluate_atomic_formula(formula, {"x": 12}) is False


def test_evaluate_le():
    formula = Le(Var("x"), IntConst(10))
    assert evaluate_atomic_formula(formula, {"x": 10}) is True
    assert evaluate_atomic_formula(formula, {"x": 11}) is False


def test_evaluate_gt():
    formula = Gt(Var("x"), IntConst(5))
    assert evaluate_atomic_formula(formula, {"x": 8}) is True
    assert evaluate_atomic_formula(formula, {"x": 3}) is False


def test_evaluate_ge():
    formula = Ge(Var("x"), IntConst(5))
    assert evaluate_atomic_formula(formula, {"x": 5}) is True
    assert evaluate_atomic_formula(formula, {"x": 3}) is False


def test_evaluate_divides():
    formula = Divides(3, Var("x"))
    assert evaluate_atomic_formula(formula, {"x": 9}) is True
    assert evaluate_atomic_formula(formula, {"x": 10}) is False


def test_evaluate_divides_negative_value():
    formula = Divides(3, Var("x"))
    assert evaluate_atomic_formula(formula, {"x": -9}) is True
    assert evaluate_atomic_formula(formula, {"x": -10}) is False

def test_evaluate_not():
    formula = Not(Lt(Var("x"), IntConst(5)))

    assert evaluate_formula(formula, {"x": 7}) is True
    assert evaluate_formula(formula, {"x": 3}) is False


"""test to evaluate logical operators"""
def test_evaluate_and():
    formula = And(
        Gt(Var("x"), IntConst(5)),
        Lt(Var("x"), IntConst(10))
    )

    assert evaluate_formula(formula, {"x": 7}) is True
    assert evaluate_formula(formula, {"x": 12}) is False


def test_evaluate_or():
    formula = Or(
        Lt(Var("x"), IntConst(5)),
        Gt(Var("x"), IntConst(10))
    )

    assert evaluate_formula(formula, {"x": 3}) is True
    assert evaluate_formula(formula, {"x": 7}) is False


def test_evaluate_nested_formula():
    formula = And(
        Or(
            Lt(Var("x"), IntConst(5)),
            Gt(Var("x"), IntConst(10))
        ),
        Ge(Var("x"), IntConst(0))
    )

    assert evaluate_formula(formula, {"x": 3}) is True
    assert evaluate_formula(formula, {"x": 12}) is True
    assert evaluate_formula(formula, {"x": -2}) is False

"""test for evaluating negated div and nested logical formulas"""
def test_evaluate_negated_divisibility():
    formula = Not(Divides(3, Var("x")))

    assert evaluate_formula(formula, {"x": 10}) is True
    assert evaluate_formula(formula, {"x": 9}) is False


def test_evaluate_nested_negation():
    formula = Not(
        And(
            Gt(Var("x"), IntConst(5)),
            Divides(3, Var("x"))
        )
    )

    assert evaluate_formula(formula, {"x": 9}) is False
    assert evaluate_formula(formula, {"x": 7}) is True

"""edge cases"""

def test_evaluate_divides_zero():
    formula = Divides(5, IntConst(0))
    assert evaluate_formula(formula, {}) is True


def test_evaluate_divides_negative():
    formula = Divides(3, Var("x"))
    assert evaluate_formula(formula, {"x": -9}) is True


def test_evaluate_nested_arithmetic():
    formula = Eq(
        Sub(
            MulConst(
                2,
                Add(Var("x"), IntConst(3))
            ),
            Var("y")
        ),
        IntConst(10)
    )

    assert evaluate_formula(
        formula,
        {"x": 4, "y": 4}
    ) is True


def test_evaluate_missing_variable():
    formula = Lt(
        Add(Var("x"), Var("y")),
        IntConst(10)
    )

    with pytest.raises(ValueError):
        evaluate_formula(formula, {"x": 3})


def test_evaluate_unsupported_quantifier():
    formula = Exists(
        "x",
        Lt(Var("x"), IntConst(5))
    )

    with pytest.raises(TypeError):
        evaluate_formula(formula, {})



def test_exists_not_supported():
    formula = Exists(
        "x",
        Gt(Var("x"), IntConst(5))
    )

    with pytest.raises(TypeError):
        evaluate_formula(formula, {})


def test_forall_not_supported():
    formula = ForAll(
        "x",
        Gt(Var("x"), IntConst(5))
    )

    with pytest.raises(TypeError):
        evaluate_formula(formula, {})