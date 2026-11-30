
#basic complexity formula
FORMULAS = {
    "F1": "EXISTS x: (2*x + y < 20) AND (3 | (x + y))",
    "F2": "EXISTS x: NOT (5 | (x + 2)) AND (3 | (2*x + y)) AND (x >= 0)",
    "F3": "EXISTS x: FORALL y: EXISTS z: (((2*x + y < z + 10) AND (3 | (x + z))) OR (y >= 0))"
}