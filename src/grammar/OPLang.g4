grammar OPLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}

//KEYWORDS
CLASS    : 'class'; 
EXTENDS  : 'extends'; 
STATIC   : 'static'; 
FINAL    : 'final'; 
IF       : 'if'; 
ELSE     : 'else'; 
FOR      : 'for'; 
DO       : 'do'; 
THEN     : 'then'; 
TO       : 'to'; 
DOWNTO   : 'downto'; 
NEW      : 'new'; 
THIS     : 'this'; 
VOID     : 'void'; 
BOOLEAN  : 'boolean'; 
INT      : 'int'; 
FLOAT    : 'float'; 
STRING   : 'string'; 
TRUE     : 'true'; 
FALSE    : 'false'; 
NIL      : 'nil'; 
BREAK    : 'break'; 
CONTINUE : 'continue'; 
RETURN   : 'return'; 
AMPERSAND: '&';
TILDE    : '~';

//IDENTIFIERS
IDENTIFIER: [a-zA-Z_][a-zA-Z0-9_]*;

//OPERATORS
PLUS     : '+';
MINUS    : '-';
MUL      : '*';
FLOAT_DIV: '/';
INT_DIV  : '\\';
MOD      : '%';
EQ       : '==';
NEQ      : '!=';
LT       : '<';
LTE      : '<=';
GT       : '>';
GTE      : '>=';
AND      : '&&';
OR       : '||';
NOT      : '!';
ASSIGN   : ':='; 
CONCAT   : '^';

//SEPARATORS
LPAREN   : '(';
RPAREN   : ')';
LBRACK   : '[';
RBRACK   : ']';
LBRACE   : '{';
RBRACE   : '}';
DOT      : '.';
COMMA    : ',';
SEMI     : ';';
COLON    : ':';

//LITERALS
INT_LIT : [0-9]+;
FLOAT_LIT : INT_LIT ('.' [0-9]* [Ee] [+-]? [0-9]+ | '.' [0-9]* | [Ee] [+-]? ([0-9]+));
STRING_LIT: '"' STR_CHAR* '"' {self.text = self.text[1:-1] };
fragment STR_CHAR: ~[\n\\"] | ESC_SEQ;
fragment ESC_SEQ: '\\' [bfrnt\\"];
//COMMENTS AND WS
LINE_COMMENT: '#' ~[\r\n]* -> skip;
BLOCK_COMMENT: '/*' .*? '*/' -> skip;
WS : [ \t\r\n\f]+ -> skip ; // skip spaces, tabs 
//ERROR
ILLEGAL_ESCAPE : '"' STR_CHAR* '\\' ~[bfrnt"\\] {self.text = self.text[1:]};
UNCLOSE_STRING: '"' STR_CHAR* ('\r\n' | '\n' | EOF) {
    if(len(self.text) >= 2 and self.text[-1] == '\n' and self.text[-2] == '\r'):
        raise UncloseString(self.text[1:])
    elif (self.text[-1] == '\n'):
        raise UncloseString(self.text[1:])
    else:
        raise UncloseString(self.text[1:])
};  
ERROR_CHAR: .;
 
//PROGRAM STRUCTURE AND DECLARATION
program: class_decl_list EOF; // write for program rule here using vardecl and funcdecl
class_decl_list : class_decl class_decl_list | class_decl;
class_decl: CLASS IDENTIFIER (EXTENDS IDENTIFIER | ) LBRACE class_mem_list RBRACE;
class_mem_list : class_mem class_mem_list | ;
class_mem : attr_decl | method_decl | constructor_decl | destructor_decl;

attr_decl : static_final_opt var_type attr_list SEMI;
static_final_opt : STATIC FINAL | FINAL STATIC | STATIC | FINAL | ;
attr_list : attr_init COMMA attr_list | attr_init;
attr_init : IDENTIFIER | IDENTIFIER ASSIGN expression;

method_decl : (STATIC | ) return_type IDENTIFIER LPAREN param_list RPAREN block_statement;
param_list : param_decl SEMI param_list | param_decl | ;
param_decl : param_type id_list; 
id_list : IDENTIFIER COMMA id_list | IDENTIFIER;

constructor_decl : default_constructor | copy_constructor | user_defined_constructor;
default_constructor : IDENTIFIER LPAREN RPAREN block_statement;
copy_constructor : IDENTIFIER LPAREN IDENTIFIER IDENTIFIER RPAREN block_statement;
user_defined_constructor : IDENTIFIER LPAREN param_list RPAREN block_statement;

destructor_decl : TILDE IDENTIFIER LPAREN RPAREN block_statement;
// TYPE
type : primitive_type | array_type | class_type ;
primitive_type : INT | FLOAT | BOOLEAN | STRING;
void_type : VOID;
array_type : element_type LBRACK INT_LIT RBRACK;
element_type : primitive_type | class_type;
class_type : IDENTIFIER;
ref_type : type AMPERSAND;
return_type : type | ref_type | void_type;
param_type : type | ref_type;
var_type : type | ref_type;
array_lit: LBRACE literal_list RBRACE;   
boolean_lit: TRUE | FALSE;
literal: INT_LIT | FLOAT_LIT | boolean_lit | STRING_LIT | NIL;
literal_list : literal COMMA literal_list | literal; 
//EXPRESSIONS
expression_list : non_empty_expression_list | ;
non_empty_expression_list: expression COMMA non_empty_expression_list | expression;
expression : relation_expression;
relation_expression : equal_expression (LT | GT | LTE | GTE) equal_expression | equal_expression;
equal_expression : logic_expression (EQ | NEQ) logic_expression | logic_expression;
logic_expression : logic_expression (AND | OR) add_expression | add_expression;
add_expression : add_expression (PLUS | MINUS) mul_expression | mul_expression;
mul_expression : mul_expression (MUL | FLOAT_DIV | INT_DIV | MOD) concat_expression | concat_expression;
concat_expression : concat_expression CONCAT not_expression | not_expression;
not_expression : NOT not_expression | unary_expression;
unary_expression : PLUS unary_expression | MINUS unary_expression | array_expression;
array_expression : array_expression LBRACK expression RBRACK | access_expression;
access_expression : access_expression DOT IDENTIFIER
                | access_expression DOT IDENTIFIER LPAREN expression_list RPAREN
                | IDENTIFIER DOT IDENTIFIER
                | IDENTIFIER DOT IDENTIFIER LPAREN expression_list RPAREN
                | primary_expression;
primary_expression : NEW IDENTIFIER LPAREN expression_list RPAREN
                | THIS
                | literal
                | array_lit
                | IDENTIFIER
                | LPAREN expression RPAREN;

//STATEMENTS
statement_list : statement statement_list | ;
statement: block_statement 
        | assign_statement SEMI 
        | if_statement 
        | for_statement 
        | break_statement SEMI 
        | continue_statement SEMI 
        | return_statement SEMI 
        | method_statement SEMI; 
block_statement : LBRACE var_decl_list statement_list RBRACE;
var_decl_list : var_decl var_decl_list | ;
var_decl : (FINAL | ) var_type var_list SEMI;
var_list : var_init COMMA var_list | var_init;
var_init : IDENTIFIER | IDENTIFIER ASSIGN expression;

assign_statement : lhs ASSIGN expression;
lhs : IDENTIFIER | access_expression DOT IDENTIFIER | THIS DOT IDENTIFIER | array_expression LBRACK expression RBRACK;

if_statement : IF expression THEN statement (ELSE statement | );
for_statement : FOR IDENTIFIER ASSIGN expression (TO | DOWNTO) expression DO statement;
break_statement : BREAK;
continue_statement : CONTINUE;
return_statement : RETURN expression;
method_statement : access_expression DOT IDENTIFIER LPAREN expression_list RPAREN;