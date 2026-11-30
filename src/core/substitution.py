from core.expressions import (Var, IntConst, Add,
 Sub, MulConst, Term,Eq, Lt, Le, Gt, Ge, Not,And,Or,
 Divides,Exists,ForAll
)

from core.variable_analysis import(
    get_variables,
    get_free_variables,
    get_bound_variables
)
# Replaces occurrences of a variable in an arithmetic term
# with another arithmetic term, returning a new AST.
def substitute_term(term, variable, replacement):

    if isinstance(term, Var):
        if term.name == variable:
            return replacement
        return term

    elif isinstance(term, IntConst):
        return term

    elif isinstance(term, Add):
        return Add(
            substitute_term(term.left, variable, replacement),
            substitute_term(term.right, variable, replacement)
        )

    elif isinstance(term, Sub):
        return Sub(
            substitute_term(term.left, variable, replacement),
            substitute_term(term.right, variable, replacement)
        )

    elif isinstance(term, MulConst):
        return MulConst(
            term.coefficient,
            substitute_term(term.term, variable, replacement)
        )

    else:
        raise TypeError(f"Unsupported term node: {type(term).__name__}")


"""substitution for atomic formulas"""
# Substitutes a variable inside an atomic comparison formula.
def substitute_atomic_formula(formula, variable, replacement):

    if isinstance(formula, Eq):
        return Eq(
            substitute_term(formula.left, variable, replacement),
            substitute_term(formula.right, variable, replacement)
        )

    elif isinstance(formula, Lt):
        return Lt(
            substitute_term(formula.left, variable, replacement),
            substitute_term(formula.right, variable, replacement)
        )

    elif isinstance(formula, Le):
        return Le(
            substitute_term(formula.left, variable, replacement),
            substitute_term(formula.right, variable, replacement)
        )

    elif isinstance(formula, Gt):
        return Gt(
            substitute_term(formula.left, variable, replacement),
            substitute_term(formula.right, variable, replacement)
        )

    elif isinstance(formula, Ge):
        return Ge(
            substitute_term(formula.left, variable, replacement),
            substitute_term(formula.right, variable, replacement)
        )

    elif isinstance(formula,Divides):
        return Divides(
            formula.divisor,
            substitute_term(formula.term,variable,replacement)
            )

    else:
        raise TypeError(
            f"Unsupported atomic formula: {type(formula).__name__}"
        )

"""combine arithmetic terms and comparision formula into one recursive function
that handles logial formulas"""

# Substitutes a variable throughout a logical formula.
def substitute_formula(formula, variable, replacement):

    if isinstance(formula, Not):
        return Not(
            substitute_formula(formula.formula, variable, replacement)
        )

    elif isinstance(formula, And):
        return And(
            substitute_formula(formula.left, variable, replacement),
            substitute_formula(formula.right, variable, replacement)
        )

    elif isinstance(formula, Or):
        return Or(
            substitute_formula(formula.left, variable, replacement),
            substitute_formula(formula.right, variable, replacement)
        )
# The Exists branch must:
# - Stop if the quantified variable is the substitution target.
# - Detect whether substitution could cause variable capture.
# - Alpha-rename the bound variable when necessary.
# - Continue substitution inside the quantified formula.
    elif isinstance(formula,Exists):

        if formula.variable == variable:
            return formula

        replacement_variables = get_variables(replacement)
        body_free_variables = get_free_variables(formula.formula)

        if(
            formula.variable in replacement_variables
            and variable in body_free_variables
        ):
            used_variables = collect_used_variables(formula,replacement)
            fresh_variable = get_free_variables(used_variables)

            renamed_body = alpha_rename_formula(
                formula.formula,
                formula.variable,
                fresh_variable
            )

            return Exists(
                fresh_variable,
                substitute_formula(
                    renamed_body,variable,replacement
                )
            )

        return Exists(
            formula.variable,
            substitute_formula(formula.formula, variable, replacement)
        )

    elif isinstance(formula, ForAll):

        if formula.variable == variable:
            return formula

        return ForAll(
            formula.variable,
            substitute_formula(formula.formula, variable, replacement)
        )
    
    else:
        return substitute_atomic_formula(formula, variable, replacement)

"""alpha renaming
renaming variables inside the terms , function should recursively inspect the term and rename 
only var matches old_variable"""

def alpha_rename_term(term, old_variable, new_variable):
    """
    Rename occurrences of a variable inside an arithmetic term.
    """

    if isinstance(term, Var):
        if term.name == old_variable:
            return Var(new_variable)

        return term

    elif isinstance(term, IntConst):
        return term

    elif isinstance(term, Add):
        return Add(
            alpha_rename_term(term.left, old_variable, new_variable),
            alpha_rename_term(term.right, old_variable, new_variable)
        )

    elif isinstance(term, Sub):
        return Sub(
            alpha_rename_term(term.left, old_variable, new_variable),
            alpha_rename_term(term.right, old_variable, new_variable)
        )

    elif isinstance(term, MulConst):
        return MulConst(
            term.coefficient,
            alpha_rename_term(term.term, old_variable, new_variable)
        )

    else:
        raise TypeError(f"Unsupported term: {type(term).__name__}")
    

"""renaming for atomic formulas each containd one or two arithmetic terms"""

def alpha_rename_atomic_formula(formula, old_variable, new_variable):
    """
    Rename a variable inside an atomic formula.
    """

    if isinstance(formula, (Eq, Lt, Le, Gt, Ge)):
        return type(formula)(
            alpha_rename_term(formula.left, old_variable, new_variable),
            alpha_rename_term(formula.right, old_variable, new_variable)
        )

    elif isinstance(formula, Divides):
        return Divides(
            formula.divisor,
            alpha_rename_term(formula.term, old_variable, new_variable)
        )

    else:
        raise TypeError(
            f"Unsupported atomic formula: {type(formula).__name__}"
        )

"""alpha renaming handling logical formulas---> AND ,OR,NOT"""

def alpha_rename_formula(formula, old_variable, new_variable):
    """
    Rename a variable throughout a logical formula,
    while respecting nested quantifier scopes.
    """

    if isinstance(formula, Not):
        return Not(
            alpha_rename_formula(
                formula.formula, old_variable, new_variable
            )
        )

    elif isinstance(formula, And):
        return And(
            alpha_rename_formula(
                formula.left, old_variable, new_variable
            ),
            alpha_rename_formula(
                formula.right, old_variable, new_variable
            )
        )

    elif isinstance(formula, Or):
        return Or(
            alpha_rename_formula(
                formula.left, old_variable, new_variable
            ),
            alpha_rename_formula(
                formula.right, old_variable, new_variable
            )
        )


    
#Recursively rename occurrences of a variable in a logical formula.

# The function respects nested quantifier scopes:
# - Stop recursion when a nested quantifier binds the variable being renamed.
# - Continue recursion when a nested quantifier binds a different variable.
    elif isinstance(formula,Exists):

        if formula.variable == old_variable:
            return formula
        return Exists(
            formula.variable,
            alpha_rename_formula(
                formula.formula, old_variable, new_variable
            )
        )

    elif isinstance(formula, ForAll):

        if formula.variable == old_variable:
            return formula

        return ForAll(
            formula.variable,
            alpha_rename_formula(
                formula.formula, old_variable,new_variable
            )
        )

    else:
        return alpha_rename_atomic_formula(
            formula, old_variable, new_variable
        )


def get_fresh_variable(used_variables):
    """
    Generate a fresh variable name that does not occur in the given set.

    The function checks candidate variable names against the existing
    variable names and returns the first unused candidate.
    """

    index = 1

    while True:
        candidate = f"v_{index}"

        if candidate not in used_variables:
            return candidate

        index += 1

def collect_used_variables(formula, replacement):
    """
    Collect all variable names used in a formula and replacement term.

    The resulting set is used to ensure that a newly generated variable
    name does not conflict with any existing variable.
    """

    formula_variables = get_variables(formula)
    replacement_variables = get_variables(replacement)

    return formula_variables | replacement_variables