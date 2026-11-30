import pytest

from core.expressions import Var, IntConst, Add, Sub, MulConst,Eq, Lt, Le, Gt, Ge,And,Or,Not,Divides,Exists,ForAll
from core.substitution import(substitute_term,
substitute_atomic_formula,
substitute_formula,
alpha_rename_term,
alpha_rename_atomic_formula,
alpha_rename_formula,
get_fresh_variable,
collect_used_variables
)

def test_substitute_matching_variable():
    term = Var("x")
    result = substitute_term(term, "x", IntConst(5))
    assert result == IntConst(5)


def test_substitute_non_matching_variable():
    term = Var("y")
    result = substitute_term(term, "x", IntConst(5))
    assert result == Var("y")


def test_substitute_integer_constant():
    term = IntConst(10)
    result = substitute_term(term, "x", IntConst(5))
    assert result == IntConst(10)


def test_substitute_addition():
    term = Add(Var("x"), Var("y"))
    result = substitute_term(term, "x", IntConst(5))

    assert result == Add(IntConst(5), Var("y"))


def test_substitute_subtraction():
    term = Sub(Var("x"), IntConst(3))
    result = substitute_term(term, "x", IntConst(5))

    assert result == Sub(IntConst(5), IntConst(3))

"""test for atomic formulas"""

def test_substitute_equality():
    formula = Eq(Var("x"), IntConst(10))
    result = substitute_atomic_formula(formula, "x", IntConst(5))

    assert result == Eq(IntConst(5), IntConst(10))


def test_substitute_less_than():
    formula = Lt(Add(MulConst(2, Var("x")), Var("y")), IntConst(15))
    result = substitute_atomic_formula(formula, "x", IntConst(5))

    assert result == Lt(
        Add(MulConst(2, IntConst(5)), Var("y")),
        IntConst(15)
    )


def test_substitute_less_equal():
    formula = Le(Var("x"), IntConst(10))
    result = substitute_atomic_formula(formula, "x", IntConst(5))

    assert result == Le(IntConst(5), IntConst(10))


def test_substitute_greater_than():
    formula = Gt(Var("x"), IntConst(10))
    result = substitute_atomic_formula(formula, "x", IntConst(5))

    assert result == Gt(IntConst(5), IntConst(10))


def test_substitute_greater_equal():
    formula = Ge(Var("x"), IntConst(10))
    result = substitute_atomic_formula(formula, "x", IntConst(5))

    assert result == Ge(IntConst(5), IntConst(10))


"""test for combined formula arithmetic + comparision"""
def test_substitute_negation():
    formula = Not(Lt(Var("x"), IntConst(10)))
    result = substitute_formula(formula, "x", IntConst(5))

    assert result == Not(Lt(IntConst(5), IntConst(10)))


def test_substitute_conjunction():
    formula = And(
        Lt(Var("x"), IntConst(10)),
        Gt(Var("y"), IntConst(2))
    )

    result = substitute_formula(formula, "x", IntConst(5))

    assert result == And(
        Lt(IntConst(5), IntConst(10)),
        Gt(Var("y"), IntConst(2))
    )


def test_substitute_disjunction():
    formula = Or(
        Eq(Var("x"), IntConst(5)),
        Lt(Var("y"), IntConst(10))
    )

    result = substitute_formula(formula, "x", IntConst(3))

    assert result == Or(
        Eq(IntConst(3), IntConst(5)),
        Lt(Var("y"), IntConst(10))
    )


def test_substitute_nested_logical_formula():
    formula = Not(
        And(
            Lt(Var("x"), IntConst(10)),
            Or(
                Gt(Var("y"), IntConst(2)),
                Eq(Var("x"), IntConst(0))
            )
        )
    )

    result = substitute_formula(formula, "x", IntConst(5))

    expected = Not(
        And(
            Lt(IntConst(5), IntConst(10)),
            Or(
                Gt(Var("y"), IntConst(2)),
                Eq(IntConst(5), IntConst(0))
            )
        )
    )

    assert result == expected


def test_substitute_non_matching_variable_in_formula():
    formula = And(
        Lt(Var("y"), IntConst(10)),
        Gt(Var("z"), IntConst(0))
    )

    result = substitute_formula(formula, "x", IntConst(5))

    assert result == formula

"""test for divisibility and negated divisibility"""

def test_substitute_divisibility():
    formula = Divides(3, Add(Var("x"), Var("y")))

    result = substitute_atomic_formula(formula, "x", IntConst(5))

    assert result == Divides(3, Add(IntConst(5), Var("y")))


def test_substitute_negated_divisibility():
    formula = Not(Divides(3, Add(Var("x"), Var("y"))))

    result = substitute_formula(formula, "x", IntConst(5))

    assert result == Not(
        Divides(3, Add(IntConst(5), Var("y")))
    )

"""test for exists(does not replace with bound var)and
(allow substitution for free variables)"""

def test_exists_does_not_replace_its_bound_variable():
    formula = Exists(
        "x",
        Gt(Add(Var("x"), Var("y")), IntConst(10))
    )

    result = substitute_formula(formula, "x", IntConst(5))

    assert result == formula


def test_exists_allows_substitution_of_free_variable():
    formula = Exists(
        "x",
        Gt(Add(Var("x"), Var("y")), IntConst(10))
    )

    result = substitute_formula(formula, "y", IntConst(5))

    expected = Exists(
        "x",
        Gt(Add(Var("x"), IntConst(5)), IntConst(10))
    )

    assert result == expected

"""It should behave exactly like Exists for substitution:
- If the quantified variable is the variable we're replacing, leave the entire formula unchanged.
- Otherwise, preserve the ForAll quantifier and substitute inside its body."""

def test_forall_does_not_replace_its_bound_variable():
    formula = ForAll(
        "x",
        Gt(Add(Var("x"), Var("y")), IntConst(10))
    )

    result = substitute_formula(formula, "x", IntConst(5))

    assert result == formula

def test_forall_allows_substitution_of_free_variable():
    formula = ForAll(
        "x",
        Gt(Add(Var("x"), Var("y")), IntConst(10))
    )

    result = substitute_formula(formula, "y", IntConst(5))

    expected = ForAll(
        "x",
        Gt(Add(Var("x"), IntConst(5)), IntConst(10))
    )

    assert result == expected

"""test for alpha renaming---> rename a matching variable
and rename inside a nester arthmetic term"""

def test_alpha_rename_matching_variable():
    term = Add(Var("x"), Var("y"))

    result = alpha_rename_term(term, "x", "z")

    expected = Add(Var("z"), Var("y"))

    assert result == expected

def test_alpha_rename_nested_term():
    term = Add(
        MulConst(2, Var("x")),
        Sub(Var("y"), IntConst(3))
    )

    result = alpha_rename_term(term, "x", "z")

    expected = Add(
        MulConst(2, Var("z")),
        Sub(Var("y"), IntConst(3))
    )

    assert result == expected

    """test for alpha rename for atomic formulas
    rename inside a comparision and divisibility"""

def test_alpha_rename_comparison():
    formula = Gt(
        Add(MulConst(2, Var("x")), Var("y")),
        IntConst(10)
    )

    result = alpha_rename_atomic_formula(formula, "x", "z")

    expected = Gt(
        Add(MulConst(2, Var("z")), Var("y")),
        IntConst(10)
    )

    assert result == expected

def test_alpha_rename_divisibility():
    formula = Divides(3, Add(Var("x"), Var("y")))

    result = alpha_rename_atomic_formula(formula, "x", "z")

    expected = Divides(3, Add(Var("z"), Var("y")))

    assert result == expected

"""test for alpha renaming to logical formulas"""
#test1: Negation
def test_alpha_rename_negation():
    formula = Not(Eq(Var("x"), IntConst(5)))

    result = alpha_rename_formula(formula, "x", "z")

    expected = Not(Eq(Var("z"), IntConst(5)))

    assert result == expected

#test2:conjunction

def test_alpha_rename_conjunction():
    """Verify variable renaming in both sides of a conjunction."""

    formula = And(
        Gt(Var("x"), IntConst(5)),
        Lt(Var("x"), IntConst(20))
    )

    result = alpha_rename_formula(formula, "x", "z")

    expected = And(
        Gt(Var("z"), IntConst(5)),
        Lt(Var("z"), IntConst(20))
    )

    assert result == expected

#test3: disjunction
def test_alpha_rename_disjunction():
    formula = Or(
        Eq(Var("x"), IntConst(5)),
        Gt(Var("y"), Var("x"))
    )

    result = alpha_rename_formula(formula, "x", "z")

    expected = Or(
        Eq(Var("z"), IntConst(5)),
        Gt(Var("y"), Var("z"))
    )

    assert result == expected

"""test for alpha renaming: Exists and Forall 
if it finds same binded variable after the outer, stops recursion
if it finds different binded variable continues the recursion into his body"""

def test_alpha_rename_stops_at_nested_exists_same_variable():
    formula = Exists(
        "x",
        And(
            Gt(Var("x"), IntConst(5)),
            Exists("x", Lt(Var("x"), IntConst(20)))
        )
    )

    result = alpha_rename_formula(
        formula.formula, "x", "z"
    )

    expected = And(
        Gt(Var("z"), IntConst(5)),
        Exists("x", Lt(Var("x"), IntConst(20)))
    )

    assert result == expected


def test_alpha_rename_continues_through_different_quantifier():
    formula = Exists(
        "x",
        And(
            Gt(Var("x"), IntConst(5)),
            ForAll(
                "y",
                Lt(Add(Var("x"), Var("y")), IntConst(20))
            )
        )
    )

    result = alpha_rename_formula(
        formula.formula, "x", "z"
    )

    expected = And(
        Gt(Var("z"), IntConst(5)),
        ForAll(
            "y",
            Lt(Add(Var("z"), Var("y")), IntConst(20))
        )
    )

    assert result == expected


"""test to avoid name conflics, get free var"""

def test_get_fresh_variable_returns_first_available_name():
    used_variables = {"x", "y", "z"}

    result = get_fresh_variable(used_variables)

    assert result == "v_1"


def test_get_fresh_variable_skips_existing_name():
    used_variables = {"x", "v_1", "v_2"}

    result = get_fresh_variable(used_variables)

    assert result == "v_3"


def test_get_fresh_variable_with_empty_set():
    used_variables = set()

    result = get_fresh_variable(used_variables)

    assert result == "v_1"


"""test to guarentee that the new name is not already used anywhere
in the formula or replacemnt term before renaming a BOUND Var"""

def test_collect_used_variables_from_formula_and_replacement():
    formula = Exists(
        "y",
        Gt(
            Add(Var("x"), Var("y")),
            IntConst(10)
        )
    )

    replacement = Add(Var("y"), IntConst(5))

    result = collect_used_variables(formula, replacement)

    assert result == {"x", "y"}


def test_collect_used_variables_with_different_variables():
    formula = Eq(Var("x"), Var("z"))
    replacement = Add(Var("y"), IntConst(5))

    result = collect_used_variables(formula, replacement)

    assert result == {"x", "y", "z"}

"""prevention of variable capture and unnecessary renaming"""

def test_exists_prevents_variable_capture():
    formula = Exists(
        "y",
        Gt(
            Add(Var("x"), Var("y")),
            IntConst(10)
        )
    )

    replacement = Add(Var("y"), IntConst(5))

    result = substitute_formula(formula, "x", replacement)

    expected = Exists(
        "v_1",
        Gt(
            Add(
                Add(Var("y"), IntConst(5)),
                Var("v_1")
            ),
            IntConst(10)
        )
    )

    assert result == expected

def test_exists_does_not_rename_when_target_is_absent():
    formula = Exists(
        "y",
        Gt(Var("y"), IntConst(10))
    )

    replacement = Add(Var("y"), IntConst(5))

    result = substitute_formula(formula, "x", replacement)

    assert result == formula