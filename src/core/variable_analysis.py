from core.expressions import (
    Var, IntConst, Add, Sub, MulConst,
    Eq, Lt, Le, Gt, Ge, Divides,
    Not, And, Or, Exists, ForAll
)

def get_variables(node):
    """Return all variable names appearing in a term or formula."""

    if isinstance(node, Var):
        return {node.name}

    elif isinstance(node, IntConst):
        return set()

    elif isinstance(node, (Add, Sub)):
        return (
            get_variables(node.left)
            | get_variables(node.right)
        )

    elif isinstance(node, MulConst):
        return get_variables(node.term)

    elif isinstance(node, (Eq, Lt, Le, Gt, Ge)):
        return (
            get_variables(node.left)
            | get_variables(node.right)
        )

    elif isinstance(node, Divides):
        return get_variables(node.term)

    elif isinstance(node, Not):
        return get_variables(node.formula)

    elif isinstance(node, (And, Or)):
        return (
            get_variables(node.left)
            | get_variables(node.right)
        )

    elif isinstance(node, (Exists, ForAll)):
        return (
            {node.variable}
            | get_variables(node.formula)
        )

"""returns free variable from the formula"""

def get_free_variables(node):
    """Return the free variables in a term or formula."""

    if isinstance(node, Var):
        return {node.name}

    elif isinstance(node, IntConst):
        return set()

    elif isinstance(node, (Add, Sub)):
        return (
            get_free_variables(node.left)
            | get_free_variables(node.right)
        )

    elif isinstance(node, MulConst):
        return get_free_variables(node.term)

    elif isinstance(node, (Eq, Lt, Le, Gt, Ge)):
        return (
            get_free_variables(node.left)
            | get_free_variables(node.right)
        )

    elif isinstance(node, Divides):
        return get_free_variables(node.term)

    elif isinstance(node, Not):
        return get_free_variables(node.formula)

    elif isinstance(node, (And, Or)):
        return (
            get_free_variables(node.left)
            | get_free_variables(node.right)
        )

    elif isinstance(node, (Exists, ForAll)):
        return (
            get_free_variables(node.formula)
            - {node.variable}
        )

    raise TypeError(f"Unsupported AST node: {type(node).__name__}")

def get_bound_variables(node):
    """Return the bound variables in a term or formula."""

    if isinstance(node, (Var, IntConst)):
        return set()

    elif isinstance(node, (Add, Sub)):
        return (
            get_bound_variables(node.left)
            | get_bound_variables(node.right)
        )

    elif isinstance(node, MulConst):
        return get_bound_variables(node.term)

    elif isinstance(node, (Eq, Lt, Le, Gt, Ge)):
        return (
            get_bound_variables(node.left)
            | get_bound_variables(node.right)
        )

    elif isinstance(node, Divides):
        return get_bound_variables(node.term)

    elif isinstance(node, Not):
        return get_bound_variables(node.formula)

    elif isinstance(node, (And, Or)):
        return (
            get_bound_variables(node.left)
            | get_bound_variables(node.right)
        )

    elif isinstance(node, (Exists, ForAll)):
        return (
            {node.variable}
            | get_bound_variables(node.formula)
        )

    raise TypeError(f"Unsupported AST node: {type(node).__name__}")