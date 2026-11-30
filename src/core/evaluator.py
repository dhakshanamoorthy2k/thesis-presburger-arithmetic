from core.expressions import (
    Var,
    IntConst,
    Add,
    Sub,
    MulConst,
    Eq,
    Lt,
    Le,
    Gt,
    Ge,
    Divides,
    And,
    Or,
    Not,
    Exists,
    ForAll
)

# Evaluates an arithmetic AST term using the supplied variable assignment.
def evaluate_term(term, assignment):

    # Retrieve the assigned integer value of a variable.
    if isinstance(term, Var):
        if term.name not in assignment:
            raise ValueError(
                f"No value provided for variable: {term.name}"
            )

        return assignment[term.name]

    # Return the value of an integer constant.
    elif isinstance(term, IntConst):
        return term.value

    # Evaluate both operands and calculate their sum.
    elif isinstance(term, Add):
        return (
            evaluate_term(term.left, assignment)
            + evaluate_term(term.right, assignment)
        )

    # Evaluate both operands and calculate their difference.
    elif isinstance(term, Sub):
        return (
            evaluate_term(term.left, assignment)
            - evaluate_term(term.right, assignment)
        )

    # Multiply the evaluated term by its integer coefficient.
    elif isinstance(term, MulConst):
        return (
            term.coefficient
            * evaluate_term(term.term, assignment)
        )

    # Reject unsupported arithmetic AST nodes.
    else:
        raise TypeError(
            f"Unsupported term node: {type(term).__name__}"
        )


"""Evaluates an atomic formula by calculating its arithmetic terms
# and checking the corresponding mathematical condition"""

def evaluate_atomic_formula(formula, assignment):

    # Evaluate both sides of an equality.
    if isinstance(formula, Eq):
        left = evaluate_term(formula.left, assignment)
        right = evaluate_term(formula.right, assignment)

        return left == right

    # Check whether the left term is less than the right term.
    elif isinstance(formula, Lt):
        left = evaluate_term(formula.left, assignment)
        right = evaluate_term(formula.right, assignment)

        return left < right

    # Check whether the left term is less than or equal to the right.
    elif isinstance(formula, Le):
        left = evaluate_term(formula.left, assignment)
        right = evaluate_term(formula.right, assignment)

        return left <= right

    # Check whether the left term is greater than the right term.
    elif isinstance(formula, Gt):
        left = evaluate_term(formula.left, assignment)
        right = evaluate_term(formula.right, assignment)

        return left > right

    # Check whether the left term is greater than or equal to the right.
    elif isinstance(formula, Ge):
        left = evaluate_term(formula.left, assignment)
        right = evaluate_term(formula.right, assignment)

        return left >= right

    # Check whether the divisor divides the evaluated term exactly.
    elif isinstance(formula, Divides):
        value = evaluate_term(formula.term, assignment)

        return value % formula.divisor == 0

    # Reject unsupported formula nodes.
    else:
        raise TypeError(
            f"Unsupported atomic formula: {type(formula).__name__}"
        )

"""combination of two function to evaluate logical formulas"""


# Evaluates logical formulas recursively using the supplied variable assignment.
def evaluate_formula(formula, assignment):

    # Evaluate the inner formula and reverse its Boolean result.
    if isinstance(formula, Not):
        return not evaluate_formula(formula.formula, assignment)

    # Both conditions must be true for conjunction.
    elif isinstance(formula, And):
        return (
            evaluate_formula(formula.left, assignment)
            and evaluate_formula(formula.right, assignment)
        )

    # At least one condition must be true for disjunction.
    elif isinstance(formula, Or):
        return (
            evaluate_formula(formula.left, assignment)
            or evaluate_formula(formula.right, assignment)
        )

    # Handle atomic formulas using the existing evaluator.
    else:
        return evaluate_atomic_formula(formula, assignment)
