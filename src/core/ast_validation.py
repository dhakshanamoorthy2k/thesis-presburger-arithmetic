from core.expressions import (
    Term, Formula,
    Var, IntConst, Add, Sub, MulConst,
    Eq, Lt, Le, Gt, Ge, Divides,
    Not, And, Or, Exists, ForAll
)
def validate_term(node):
    """Checks whether the given AST node belongs to the Term category.
    Raises TypeError if the node is not an arithmetic term."""

    if not isinstance(node, Term):
        raise TypeError(
            f"Expected a Term, got {type(node).__name__}"
        )


def validate_formula(node):
    """# Checks whether the given AST node belongs to the Formula category.
        # Raises TypeError if the node is not a logical formula."""

    if not isinstance(node, Formula):
        raise TypeError(
            f"Expected a Formula, got {type(node).__name__}"
        )

# Recursively validates an arithmetic term by checking each AST node
# and its children to ensure that the expression has a valid structure.

def validate_term_recursive(node):
    """ # Check that a variable has a non-empty string as its name."""

    if isinstance(node, Var):
        if not isinstance(node.name, str) or not node.name:
            raise ValueError(
                "Variable name must be a non-empty string"
            )

     # Check that an integer constant contains a valid integer value.
    elif isinstance(node, IntConst):
        if not isinstance(node.value, int) or isinstance(node.value, bool):
            raise ValueError(
                "Integer constant must be an integer"
            )

    #Recursively validate both operands of addition or subtraction.
    elif isinstance(node, (Add, Sub)):
        validate_term_recursive(node.left)
        validate_term_recursive(node.right)

    # Check the multiplication coefficient and recursively validate
    # the arithmetic term being multiplied.
    elif isinstance(node, MulConst):
        if not isinstance(node.coefficient, int) or isinstance(node.coefficient, bool):
            raise ValueError(
                "Multiplication coefficient must be an integer"
            )

        validate_term_recursive(node.term)

     # Reject any AST node that is not a supported arithmetic term.
    else:
        raise TypeError(
            f"Unsupported term node: {type(node).__name__}"
        )

#############################################################
#############################################################

# Recursively validates a logical formula by checking its structure,
# validating arithmetic terms, and checking nested logical formulas.
def validate_formula_recursive(node):

    # Validate both terms in an atomic comparison.
    if isinstance(node, (Eq, Lt, Le, Gt, Ge)):
        validate_term_recursive(node.left)
        validate_term_recursive(node.right)

    # Check that divisibility has a positive integer divisor
    # and that its arithmetic term is valid.
    elif isinstance(node, Divides):
        if (
            not isinstance(node.divisor, int)
            or isinstance(node.divisor, bool)
            or node.divisor <= 0
        ):
            raise ValueError(
                "Divisor must be a positive integer"
            )

        validate_term_recursive(node.term)

    # Validate the formula inside NOT.
    elif isinstance(node, Not):
        validate_formula_recursive(node.formula)

    # Validate both formulas inside AND or OR.
    elif isinstance(node, (And, Or)):
        validate_formula_recursive(node.left)
        validate_formula_recursive(node.right)

    # Check the quantified variable and validate its formula.
    elif isinstance(node, (Exists, ForAll)):
        if not isinstance(node.variable, str) or not node.variable:
            raise ValueError(
                "Quantified variable must be a non-empty string"
            )

        validate_formula_recursive(node.formula)

    # Reject unsupported formula nodes.
    else:
        raise TypeError(
            f"Unsupported formula node: {type(node).__name__}"
        )