from core.tokens import Token
from core.expressions import (
    Var, IntConst, Add, Sub, MulConst,
    Eq, Lt, Le, Gt, Ge, Divides,  And, Or, Not,
    Exists, ForAll
)

class Parser:
    #revcieves the tokens,store inside parser,start reading from position 0
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    #look at the current token without moving forward
    def peek(self):
        if self.position >= len(self.tokens):
            raise SyntaxError("Unexpected end of input")
        return self.tokens[self.position]

    #read the currrent token and move forward to the next token
    def advance(self):
        current = self.peek()
        self.position += 1
        return current

    #suppose the parser excepts EXISTS, but the iput contains FORALL
    #instead of crashing, we can raise a syntax error with a message that indicates what was expected and what was found
    def expect(self, token_type):

        current = self.peek()

        if current.type == token_type:
            return self.advance()

        raise SyntaxError(
            f"Expected {token_type}, "
            f"but found {current.type} "
            f"at position {current.position}"
        )

    #parse_atom is a method that parses 
    # an atomic formula, which can be either an 
    # integer constant or a variable. 
    # It checks the type of the current token 
    # and creates the corresponding AST node (IntConst or Var). 
    # If the token is neither an integer nor a variable, it raises a SyntaxError with a message indicating what was expected and what was found.
    
    def parse_atom(self):
        current = self.peek()

        # Parse an integer constant.
        if current.type == "INTEGER":
            token = self.advance()
            return IntConst(int(token.value))

        # Parse a variable.
        elif current.type == "VARIABLE":
            token = self.advance()
            return Var(token.value)

        # Parse a parenthesized arithmetic expression.
        elif current.type == "LPAREN":
            self.advance()
            expression = self.parse_expression()
            self.expect("RPAREN")
            return expression

        else:
            raise SyntaxError(
                f"Expected an integer, variable, or "
                f"parenthesized expression, but found "
                f"{current.type} at position {current.position}"
            )

    
    def parse_product(self):
        sign = 1

        # Handle an optional unary plus or minus.
        if self.peek().type == "PLUS":
            self.advance()

        elif self.peek().type == "MINUS":
            self.advance()
            sign = -1

        current = self.peek()

        # Handle an integer constant or constant multiplication.
        if current.type == "INTEGER":
            number = int(self.advance().value)
            coefficient = sign * number

            # Explicit multiplication: 3 * x
            if self.peek().type == "STAR":
                self.advance()
                term = self.parse_atom()
                return MulConst(coefficient, term)

            # Implicit multiplication: 3x
            elif self.peek().type == "VARIABLE":
                term = self.parse_atom()
                return MulConst(coefficient, term)

            # A standalone integer constant.
            return IntConst(coefficient)

        # Handle a variable or parenthesized expression.
        term = self.parse_atom()

        # Apply a negative sign to the term.
        if sign == -1:
            return MulConst(-1, term)

        return term

    
    #parse_expression:
    #Parse the first multiplication term.
    # Check whether the next token is PLUS or MINUS.
    # Parse the next multiplication term.
    # Construct an Add or Sub node.
    # Continue until there are no more addition or subtraction operators.
    def parse_expression(self):

        #parse the first multiplication term
        left = self.parse_product()

        #continue while add or multiplication operators are present
        while self.peek().type in ("PLUS", "MINUS"):
            operator = self.advance()
            right = self.parse_product()

        #construct the AST node
            if operator.type == "PLUS":
                left = Add(left, right)
            elif operator.type == "MINUS":
                left = Sub(left, right)

        return left

    
    def parse_atomic_formula(self):

        left = self.parse_expression()
        if self.peek().type not in ("EQ", "LT", "LE", "GT", "GE"):
            current = self.peek()
            raise SyntaxError(
                f"Expected a comparison operator, "
                f"but found {current.type} "
                f"at position {current.position}"
            )

        operator = self.advance()

        right = self.parse_expression()

        if operator.type == "EQ":
            return Eq(left, right)

        elif operator.type == "LT":
            return Lt(left, right)

        elif operator.type == "LE":
            return Le(left, right)

        elif operator.type == "GT":
            return Gt(left, right)

        elif operator.type == "GE":
            return Ge(left, right)

        else:
            raise SyntaxError(
            f"Expected a comparison operator, "
            f"but found {operator.type}"
        )

    def parse_divisibility(self):
        divisor_token = self.expect("INTEGER")
        divisor = int(divisor_token.value)

        if self.peek().type == "DIVIDES":
            self.advance()  # consume the 'DIVIDES' token
            term = self.parse_expression()
            return Divides(divisor, term)
        elif self.peek().type == "NOT_DIVIDES":
            self.advance()  # consume the 'NOT_DIVIDES' token
            term = self.parse_expression()
            return Not(Divides(divisor, term))
        else:
            raise SyntaxError(
                f"Expected 'DIVIDES' or 'NOT_DIVIDES', "
            )

    
    def is_parenthesized_term_in_comparison(self):
        # This helper determines whether an opening parenthesis
        # begins an arithmetic term that is followed by a comparison.

        if self.peek().type != "LPAREN":
            return False

        depth = 0
        position = self.position

        # Scan tokens without changing the actual parser position.
        while position < len(self.tokens):
            token_type = self.tokens[position].type

            if token_type == "LPAREN":
                depth += 1

            elif token_type == "RPAREN":
                depth -= 1
                
                if depth == 0:
                    next_position = position + 1

                    if next_position < len(self.tokens):
                        next_type = self.tokens[next_position].type

                        return next_type in ("EQ", "LT", "LE", "GT", "GE")
                    return False
            

            position += 1
        return False
       


    #parse_logical formulas
    def parse_not(self):

        if self.peek().type == "NOT":
            self.advance()  # consume the 'NOT' token
            formula = self.parse_not()
            return Not(formula)

        elif(
            self.peek().type == "LPAREN" and
            not self.is_parenthesized_term_in_comparison()
        ):
            self.advance()  # consume the '(' token
            formula = self.parse_or()
            self.expect("RPAREN")  # expect ')'
            return formula

        elif self.peek().type in ("EXISTS", "FORALL"):
            return self.parse_quantified_formula()
        
        elif(
            self.peek().type == "INTEGER" and
            self.position + 1 < len(self.tokens) and
            self.tokens[self.position + 1].type in ("DIVIDES", "NOT_DIVIDES")
        ):
            return self.parse_divisibility()

        else:
            return self.parse_atomic_formula()

    def parse_and(self):
        left = self.parse_not()

        while self.peek().type == "AND":
            self.advance()  # consume 'AND'
            right = self.parse_not()
            left = And(left, right)

        return left

    def parse_or(self):
        left = self.parse_and()

        while self.peek().type == "OR":
            self.advance()  # consume 'OR'
            right = self.parse_and()
            left = Or(left, right)

        return left

    #parse_quantified_formula:This method handles existential and universal quantifiers.
    def parse_quantified_formula(self):
        if self.peek().type == "EXISTS":
            self.advance()  # consume 'EXISTS'
            variable_token = self.expect("VARIABLE")
            variable = variable_token.value
            self.expect("COLON")  # expect ':'
            formula = self.parse_or()
            return Exists(variable, formula)
        
        elif self.peek().type == "FORALL":
            self.advance()  # consume 'FORALL'
            variable_token = self.expect("VARIABLE")
            variable = variable_token.value
            self.expect("COLON")  # expect ':'
            formula = self.parse_or()
            return ForAll(variable, formula)

        else:
            raise SyntaxError(
                f"Expected 'EXISTS' or 'FORALL', "
               
            )

    def parse_formula(self):
        formula = self.parse_or()

        self.expect("EOF")  # Ensure that we have consumed all tokens
        return formula