from utils import Parser


def test_001():
    """Test basic class with main method"""
    source = """class Program { static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_002():
    """Test method with parameters"""
    source = """class Math { int add(int a; int b) { return a + b; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_003():
    """Test class with attribute declaration"""
    source = """class Test { int x; static void main() { x := 42; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_004():
    """Test class with string attribute"""
    source = """class Test { string name; static void main() { name := "Alice"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_005():
    """Test final attribute declaration"""
    source = """class Constants { final float PI := 3.14159; static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_006():
    """Test if-else statement"""
    source = """class Test { 
        static void main() { 
            if (x > 0) then { 
                io.writeStrLn("positive"); 
            } else { 
                io.writeStrLn("negative"); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_007():
    """Test for loop with to keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 1 to 10 do { 
                i := i + 1; 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_008():
    """Test for loop with downto keyword"""
    source = """class Test { 
        static void main() { 
            int i;
            for i := 10 downto 1 do { 
                io.writeInt(i); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_009():
    """Test array declaration and access"""
    source = """class Test { 
        static void main() { 
            int[3] arr := {1, 2, 3};
            int first;
            first := arr[0];
            arr[1] := 42;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_010():
    """Test string concatenation and object creation"""
    source = """class Test { 
        static void main() { 
            string result;
            Test obj;
            result := "Hello" ^ " " ^ "World";
            obj := new Test();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_011():
    """Test parser error: missing closing brace in class declaration"""
    source = """class Test { int x := 1; """  # Thiếu dấu }
    expected = "Error on line 1 col 25: <EOF>"
    assert Parser(source).parse() == expected
    
def test_012():
    """Example 1"""
    source = """
class Example1 {
    int factorial(int n){
        if n == 0 then return 1; else return n * this.factorial(n - 1);
    }

    void main(){
        int x;
        x := io.readInt();
        io.writeIntLn(this.factorial(x));
    }
}
""" 
    expected = "success"
    assert Parser(source).parse() == expected

def test_013():
    """Example 2"""
    source = """
class Shape {
    float length, width;
    float getArea() {}
    Shape(float length, width){
        this.length := length;
        this.width := width;
    }
}

class Rectangle extends Shape {
    float getArea(){
        return this.length * this.width;
    }
}

class Triangle extends Shape {
    float getArea(){
        return this.length * this.width / 2;
    }
}

class Example2 {
    void main(){
        Shape s;
        s := new Rectangle(3,4);
        io.writeFloatLn(s.getArea());
        s := new Triangle(3,4);
        io.writeFloatLn(s.getArea());
    }
}
""" 
    expected = "success"
    assert Parser(source).parse() == expected

def test_014():
    """Example 3"""
    source = """
class Rectangle {
    float length, width;
    static int count;
    
    ## Default constructor
    Rectangle() {
        this.length := 1.0;
        this.width := 1.0;
        Rectangle.count := Rectangle.count + 1;
    }
    
    ## Copy constructor
    Rectangle(Rectangle other) {
        this.length := other.length;
        this.width := other.width;
        Rectangle.count := Rectangle.count + 1;
    }
    
    ## User-defined constructor
    Rectangle(float length, width) {
        this.length := length;
        this.width := width;
        Rectangle.count := Rectangle.count + 1;
    }
    
    ## Destructor
    ~Rectangle() {
        Rectangle.count := Rectangle.count - 1;
        io.writeStrLn("Rectangle destroyed");
    }
    
    float getArea() {
        return this.length * this.width;
    }
    
    static int getCount() {
        return Rectangle.count;
    }
}

class Example3 {
    void main() {
        ## Using different constructors
        Rectangle r1 := new Rectangle();           ## Default constructor
        Rectangle r2 := new Rectangle(5.0, 3.0);  ## User-defined constructor
        Rectangle r3 := new Rectangle(r2);        ## Copy constructor
        
        io.writeFloatLn(r1.getArea());  ## 1.0
        io.writeFloatLn(r2.getArea());  ## 15.0
        io.writeFloatLn(r3.getArea());  ## 15.0
        io.writeIntLn(Rectangle.getCount());  ## 3
        
        ## Destructors will be called automatically when objects go out of scope
    }
}
""" 
    expected = "success"
    assert Parser(source).parse() == expected

def test_015():
    """Example 4"""
    source = """
class MathUtils {
    static void swap(int & a; int & b) {
        int temp := a;
        a := b;
        b := temp;
    }
    
    static void modifyArray(int[5] & arr; int index; int value) {
        arr[index] := value;
    }
    
    static int & findMax(int[5] & arr) {
        int & max := arr[0];
        for i := 1 to 4 do {
            if (arr[i] > max) then {
                max := arr[i];
            }
        }
        return max;
    }
}

class StringBuilder {
    string & content;
    
    StringBuilder(string & content) {
        this.content := content;
    }
    
    StringBuilder & append(string & text) {
        this.content := this.content ^ text;
        return this;
    }
    
    StringBuilder & appendLine(string & text) {
        this.content := this.content ^ text ^ "\\n";
        return this;
    }
    
    string & toString() {
        return this.content;
    }
}

class Example4 {
    void main() {
        ## Reference variables
        int x := 10, y := 20;
        int & xRef := x;
        int & yRef := y;
        int[5] numbers := {1, 2, 3, 4, 5};
        int & maxRef := MathUtils.findMax(numbers);
        string text := "Hello";
        StringBuilder & builder := new StringBuilder(text);

        io.writeIntLn(xRef);  ## 10
        io.writeIntLn(yRef);  ## 20
        
        ## Pass by reference
        MathUtils.swap(x, y);
        io.writeIntLn(x);  ## 20
        io.writeIntLn(y);  ## 10
        
        ## Array references
        MathUtils.modifyArray(numbers, 2, 99);
        io.writeIntLn(numbers[2]);  ## 99
        
        ## Reference return
        maxRef := 100;
        io.writeIntLn(numbers[2]);  ## 100
        
        ## Method chaining with references
        builder.append(" ").append("World").appendLine("!");
        io.writeStrLn(builder.toString());  ## "Hello World!\\n"
    }
}
""" 
    expected = "success"
    assert Parser(source).parse() == expected

def test_016():
    """Test block comment"""
    source = """
/* This is a block comment */
class Test { static void main() {} }
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_017():
    """Test line comment"""
    source = """
# This is a line comment
class Test { static void main() {} }
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_018():
    """Test multiple comments"""
    source = """
/* Block comment 1 */
class Test { 
    # Line comment
    static void main() { 
        /* Another block comment */
        int x := 5; # End line comment
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_019():
    """Test integer literals"""
    source = """
class Test { 
    static void main() { 
        int a := 0;
        int b := 100;
        int c := 255;
        int d := 2500;
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_020():
    """Test float literals"""
    source = """
class Test { 
    static void main() { 
        float a := 9.0;
        float b := 12e8;
        float c := 1.;
        float d := 0.33E-3;
        float e := 128e+42;
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_021():
    """Test boolean literals"""
    source = """
class Test { 
    static void main() { 
        boolean t := true;
        boolean f := false;
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_022():
    """Test string literals with escape sequences"""
    source = """
class Test { 
    static void main() { 
        string s1 := "Hello World";
        string s2 := "Tab\\tcharacter";
        string s3 := "Quote: \\"Hello\\"";
        string s4 := "Newline\\nCharacter";
        string s5 := "Backslash\\\\character";
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_023():
    """Test array literals"""
    source = """
class Test { 
    static void main() { 
        int[3] arr1 := {1, 2, 3};
        float[3] arr2 := {2.3, 4.2, 102e3};
        boolean[2] arr3 := {true, false};
        string[2] arr4 := {"hello", "world"};
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_024():
    """Test identifiers"""
    source = """
class MyClass123 { 
    int _variable;
    static void methodName() {
        int CamelCase := 5;
        int snake_case := 10;
        int MiXeD_CaSe := 15;
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_025():
    """Test all operators"""
    source = """
class Test { 
    static void main() { 
        int a := 5 + 3 - 2 * 4 / 2;
        int b := 10 \\ 3;
        int c := 10 % 3;
        boolean d := (a == b) && (c != 0) || (a > b) && (c < 100);
        boolean e := !(a <= b) || (c >= 0);
        string s := "Hello" ^ " " ^ "World";
    } 
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_026():
    """Test empty class"""
    source = """class EmptyClass {}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_027():
    """Test class with inheritance"""
    source = """
class Parent {}
class Child extends Parent {}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_028():
    """Test multiple classes"""
    source = """
class A {}
class B {}
class C extends A {}
class D extends B {}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_029():
    """Test class with only static members"""
    source = """
class Utilities {
    static int value := 42;
    static void helper() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_030():
    """Test class with mixed members"""
    source = """
class MixedClass {
    int instanceVar;
    static int staticVar;
    final int constant := 100;
    static final int GLOBAL_CONSTANT := 200;
    
    void instanceMethod() {}
    static void staticMethod() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_031():
    """Test multiple attribute declarations"""
    source = """
class Test {
    int x, y, z;
    float a := 1.0, b := 2.0;
    boolean flag1, flag2 := true;
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_032():
    """Test final attributes with initialization"""
    source = """
class Constants {
    final int MAX_SIZE := 100;
    final float PI := 3.14159;
    final string GREETING := "Hello";
    final boolean DEBUG := true;
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_033():
    """Test static final attributes"""
    source = """
class Config {
    static final int BUFFER_SIZE := 1024;
    final static string VERSION := "1.0";
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_034():
    """Test array attributes"""
    source = """
class ArrayTest {
    int[10] numbers;
    float[5] weights := {1.0, 2.0, 3.0, 4.0, 5.0};
    string[3] names;
    boolean[2] flags := {true, false};
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_035():
    """Test reference attributes"""
    source = """
class RefTest {
    int & refInt;
    float & refFloat;
    string & refString;
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_036():
    """Test methods with different return types"""
    source = """
class ReturnTypes {
    int getInt() { return 0; }
    float getFloat() { return 3.14; }
    boolean getBool() { return true; }
    string getString() { return "hello"; }
    void doNothing() {}
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_037():
    """Test methods with multiple parameters"""
    source = """
class Parameters {
    int add(int a; int b) { return a + b; }
    float multiply(float x; float y; float z) { return x * y * z; }
    void process(int count; string name; boolean flag) {}
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_038():
    """Test reference parameters"""
    source = """
class RefParams {
    void swap(int & a; int & b) {
        int temp := a;
        a := b;
        b := temp;
    }
    void modifyArray(int[5] & arr; int index; int value) {
        arr[index] := value;
    }
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_039():
    """Test reference return types"""
    source = """
class RefReturns {
    int & getReference(int & x) { return x; }
    string & getStringRef(string & s) { return s; }
    int[5] & getArrayRef(int[5] & arr) { return arr; }
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_040():
    """Test static methods"""
    source = """
class StaticMethods {
    static int staticAdd(int a; int b) { return a + b; }
    static void staticPrint(string msg) {}
    static boolean staticCheck() { return true; }
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_041():
    """Test default constructor"""
    source = """
class TestClass {
    int value;
    
    TestClass() {
        this.value := 0;
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_042():
    """Test copy constructor"""
    source = """
class TestClass {
    int value;
    
    TestClass(TestClass other) {
        this.value := other.value;
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_043():
    """Test user-defined constructor"""
    source = """
class TestClass {
    int x, y;
    
    TestClass(int x; int y) {
        this.x := x;
        this.y := y;
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_044():
    """Test multiple constructors"""
    source = """
class TestClass {
    int value;
    string name;
    
    TestClass() {
        this.value := 0;
        this.name := "default";
    }
    
    TestClass(int v) {
        this.value := v;
        this.name := "custom";
    }
    
    TestClass(TestClass other) {
        this.value := other.value;
        this.name := other.name;
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_045():
    """Test destructor"""
    source = """
class TestClass {
    int value;
    
    ~TestClass() {
        io.writeStrLn("Object destroyed");
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_046():
    """Test constructor and destructor together"""
    source = """
class TestClass {
    int value;
    
    TestClass() {
        this.value := 42;
    }
    
    TestClass(int v) {
        this.value := v;
    }
    
    ~TestClass() {
        io.writeStrLn("Cleanup");
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_047():
    """Test primitive types"""
    source = """
class Types {
    int intVar;
    float floatVar;
    boolean boolVar;
    string stringVar;
    
    void method() {
        int localInt := 42;
        float localFloat := 3.14;
        boolean localBool := true;
        string localString := "test";
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_048():
    """Test array types"""
    source = """
class Arrays {
    int[10] intArray;
    float[5] floatArray;
    boolean[3] boolArray;
    string[7] stringArray;
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_049():
    """Test class types"""
    source = """
class MyClass {}

class TestClass {
    MyClass obj;
    
    void method() {
        MyClass local := new MyClass();
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_050():
    """Test reference types"""
    source = """
class RefTypes {
    int & intRef;
    float & floatRef;
    boolean & boolRef;
    string & stringRef;
    int[5] & arrayRef;
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_051():
    """Test arithmetic expressions"""
    source = """
class ArithmeticTest {
    static void main() {
        int a := 5 + 3;
        int b := 10 - 4;
        int c := 6 * 7;
        float d := 15.0 / 3.0;
        int e := 17 \\ 5;
        int f := 17 % 5;
        int g := +42;
        int h := -10;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_052():
    """Test boolean expressions"""
    source = """
class BooleanTest {
    static void main() {
        boolean a := true && false;
        boolean b := true || false;
        boolean c := !true;
        boolean d := (true && false) || (!false);
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_053():
    """Test relational expressions"""
    source = """
class RelationalTest {
    static void main() {
        boolean a := 5 == 5;
        boolean b := 3 != 7;
        boolean c := 10 > 5;
        boolean d := 2 < 8;
        boolean e := 5 >= 5;
        boolean f := 3 <= 9;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_054():
    """Test string expressions"""
    source = """
class StringTest {
    static void main() {
        string a := "Hello" ^ " " ^ "World";
        string b := "Number: " ^ "42";
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_055():
    """Test index expressions"""
    source = """
class IndexTest {
    static void main() {
        int[5] arr := {1, 2, 3, 4, 5};
        int first := arr[0];
        int last := arr[4];
        int middle := arr[2];
        arr[1] := 10;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_056():
    """Test member access expressions"""
    source = """
class TestClass {
    int value;
    static int staticValue;
    
    int getValue() { return this.value; }
    static int getStaticValue() { return TestClass.staticValue; }
    
    static void main() {
        TestClass obj := new TestClass();
        int a := obj.value;
        int b := obj.getValue();
        int c := TestClass.staticValue;
        int d := TestClass.getStaticValue();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_057():
    """Test object creation expressions"""
    source = """
class TestClass {
    TestClass() {}
    TestClass(int x) {}
    
    static void main() {
        TestClass obj1 := new TestClass();
        TestClass obj2 := new TestClass(42);
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_058():
    """Test this expressions"""
    source = """
class TestClass {
    int value;
    
    void setValue(int v) {
        this.value := v;
    }
    
    TestClass getThis() {
        return this;
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_059():
    """Test operator precedence"""
    source = """
class PrecedenceTest {
    static void main() {
        int a := 2 + 3 * 4;        # Should be 2 + (3 * 4) = 14
        int b := (2 + 3) * 4;      # Should be (2 + 3) * 4 = 20
        boolean c := !true || false && true;  # Should be (!true) || (false && true)
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_060():
    """Test complex expressions"""
    source = """
class ComplexTest {
    int[3] arr := {1, 2, 3};
    
    int getValue(int index) { return this.arr[index]; }
    
    static void main() {
        ComplexTest obj := new ComplexTest();
        int result := obj.getValue(1) + obj.arr[0] * 2;
        boolean flag := (result > 0) && (obj.arr[2] < 10);
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_061():
    """Test block statements"""
    source = """
class BlockTest {
    static void main() {
        {
            int x := 5;
            float y := 3.14;
            {
                string s := "nested";
                boolean flag := true;
            }
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_062():
    """Test assignment statements"""
    source = """
class AssignmentTest {
    int globalVar;
    
    static void main() {
        int x;
        float y;
        boolean z;
        string s;
        
        x := 42;
        y := 3.14;
        z := true;
        s := "hello";
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_063():
    """Test if statements without else"""
    source = """
class IfTest {
    static void main() {
        int x := 5;
        if x > 0 then {
            io.writeStrLn("positive");
        }
        if x == 5 then
            io.writeStrLn("five");
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_064():
    """Test if statements with else"""
    source = """
class IfElseTest {
    static void main() {
        int x := 5;
        if x > 0 then {
            io.writeStrLn("positive");
        } else {
            io.writeStrLn("negative or zero");
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_065():
    """Test nested if statements"""
    source = """
class NestedIfTest {
    static void main() {
        int x := 5;
        if x > 0 then {
            if x > 10 then {
                io.writeStrLn("big positive");
            } else {
                io.writeStrLn("small positive");
            }
        } else {
            io.writeStrLn("not positive");
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_066():
    """Test for loop with to"""
    source = """
class ForToTest {
    static void main() {
        int i;
        for i := 1 to 10 do {
            io.writeIntLn(i);
        }
        
        for i := 0 to 5 do
            io.writeInt(i);
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_067():
    """Test for loop with downto"""
    source = """
class ForDowntoTest {
    static void main() {
        int i;
        for i := 10 downto 1 do {
            io.writeIntLn(i);
        }
        
        for i := 5 downto 0 do
            io.writeInt(i);
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_068():
    """Test nested for loops"""
    source = """
class NestedForTest {
    static void main() {
        int i, j;
        for i := 1 to 3 do {
            for j := 1 to 3 do {
                io.writeInt(i * j);
            }
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_069():
    """Test break statement"""
    source = """
class BreakTest {
    static void main() {
        int i;
        for i := 1 to 10 do {
            if i == 5 then {
                break;
            }
            io.writeIntLn(i);
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_070():
    """Test continue statement"""
    source = """
class ContinueTest {
    static void main() {
        int i;
        for i := 1 to 10 do {
            if i % 2 == 0 then {
                continue;
            }
            io.writeIntLn(i);
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_071():
    """Test return statements"""
    source = """
class ReturnTest {
    int getValue() {
        return 0;
    }
    
    string getName() {
        return "test";
    }
    
    void doSomething() {
        if true then {
            return;
        }
        io.writeStrLn("unreachable");
    }
    
    static void main() {}
}
"""
    expected = "Error on line 13 col 18: ;"
    assert Parser(source).parse() == expected


def test_072():
    """Test method invocation statements"""
    source = """
class MethodCallTest {
    void helper() {
        io.writeStrLn("helper called");
    }
    
    static void staticHelper() {
        io.writeStrLn("static helper called");
    }
    
    static void main() {
        MethodCallTest obj := new MethodCallTest();
        obj.helper();
        MethodCallTest.staticHelper();
        io.writeStrLn("hello");
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_073():
    """Test complex statement combinations"""
    source = """
class ComplexStatements {
    static void main() {
        int i;
        for i := 1 to 5 do {
            if i % 2 == 0 then {
                {
                    string msg := "even: ";
                    io.writeStr(msg);
                    io.writeIntLn(i);
                }
            } else {
                io.writeStr("odd: ");
                io.writeIntLn(i);
            }
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_074():
    """Test all IO operations"""
    source = """
class IOTest {
    static void main() {
        int x := io.readInt();
        float y := io.readFloat();
        boolean b := io.readBool();
        string s := io.readStr();
        
        io.writeInt(x);
        io.writeIntLn(x);
        io.writeFloat(y);
        io.writeFloatLn(y);
        io.writeBool(b);
        io.writeBoolLn(b);
        io.writeStr(s);
        io.writeStrLn(s);
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_075():
    """Test inheritance hierarchy"""
    source = """
class Animal {
    string name;
    void speak() {}
}

class Dog extends Animal {
    void speak() {
        io.writeStrLn("Woof!");
    }
}

class Cat extends Animal {
    void speak() {
        io.writeStrLn("Meow!");
    }
}

class Test {
    static void main() {
        Dog d := new Dog();
        Cat c := new Cat();
        d.speak();
        c.speak();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_076():
    """Test method overriding"""
    source = """
class Base {
    int getValue() {
        return 1;
    }
    
    void display() {
        io.writeStrLn("Base");
    }
}

class Derived extends Base {
    int getValue() {
        return 2;
    }
    
    void display() {
        io.writeStrLn("Derived");
    }
}

class Test {
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_077():
    """Test polymorphism"""
    source = """
class Shape {
    float getArea() { return 0.0; }
}

class Circle extends Shape {
    float radius;
    
    Circle(float r) {
        this.radius := r;
    }
    
    float getArea() {
        return 3.14 * this.radius * this.radius;
    }
}

class Test {
    static void main() {
        Shape s := new Circle(5.0);
        float area := s.getArea();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_078():
    """Test variable scope"""
    source = """
class ScopeTest {
    int classVar := 10;
    static int staticVar := 20;
    
    void method(int param) {
        int localVar := 30;
        {
            int blockVar := 40;
            classVar := localVar + blockVar + param;
        }
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_079():
    """Test method parameter scope"""
    source = """
class ParamScopeTest {
    void method1(int a; float b; string c) {
        int result := a + 10;
        float calc := b * 2.0;
        string msg := c ^ " processed";
    }
    
    void method2(int x; int y) {
        if x > y then {
            int temp := x;
            x := y;
            y := temp;
        }
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_080():
    """Test nested scope access"""
    source = """
class NestedScopeTest {
    int globalVar := 100;
    
    void outerMethod() {
        int outerVar := 200;
        {
            int innerVar := 300;
            globalVar := outerVar + innerVar;
            {
                int deepVar := 400;
                outerVar := globalVar + deepVar;
            }
        }
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_081():
    """Test missing semicolon after attribute declaration"""
    source = """
class Test {
    int x := 5
    static void main() {}
}
"""
    expected = "Error on line 4 col 4: static"
    assert Parser(source).parse() == expected


def test_082():
    """Test missing closing brace in method"""
    source = """
class Test {
    void method() {
        int x := 5;
    # Missing closing brace
    static void main() {}
}
"""
    expected = "Error on line 6 col 4: static"
    assert Parser(source).parse() == expected


def test_083():
    """Test invalid identifier starting with number"""
    source = """
class Test {
    int 123invalid;
    static void main() {}
}
"""
    expected = "Error on line 3 col 8: 123"
    assert Parser(source).parse() == expected


def test_084():
    """Test missing 'then' in if statement"""
    source = """
class Test {
    static void main() {
        if true {
            io.writeStrLn("hello");
        }
    }
}
"""
    expected = "Error on line 4 col 16: {"
    assert Parser(source).parse() == expected


def test_085():
    """Test missing 'do' in for statement"""
    source = """
class Test {
    static void main() {
        int i;
        for i := 1 to 10 {
            io.writeIntLn(i);
        }
    }
}
"""
    expected = "Error on line 5 col 25: {"
    assert Parser(source).parse() == expected


def test_086():
    """Test invalid array size"""
    source = """
class Test {
    int[3.14] invalidArray;
    static void main() {}
}
"""
    expected = "Error on line 3 col 8: 3.14"
    assert Parser(source).parse() == expected


def test_087():
    """Test missing return type in method"""
    source = """
class Test {
    getValue() {
        return 0;
    }
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_088():
    """Test missing assignment operator"""
    source = """
class Test {
    static void main() {
        int x;
        x 42;
    }
}
"""
    expected = "Error on line 5 col 10: 42"
    assert Parser(source).parse() == expected

def test_089():
    """Test missing parentheses in method declaration"""
    source = """
class Test {
    int getValue {
        return 0;
    }
    static void main() {}
}
"""
    expected = "Error on line 3 col 17: {"
    assert Parser(source).parse() == expected


def test_090():
    """Test missing class name"""
    source = """
class {
    static void main() {}
}
"""
    expected = "Error on line 2 col 6: {"
    assert Parser(source).parse() == expected


def test_091():
    """Test invalid extends clause"""
    source = """
class Child extends {
    static void main() {}
}
"""
    expected = "Error on line 2 col 20: {"
    assert Parser(source).parse() == expected


def test_092():
    """Test missing comma in parameter list"""
    source = """
class Test {
    void method(int a int b) {}
    static void main() {}
}
"""
    expected = "Error on line 3 col 22: int"
    assert Parser(source).parse() == expected


def test_093():
    """Test missing closing bracket in array access"""
    source = """
class Test {
    static void main() {
        int[5] arr := {1, 2, 3, 4, 5};
        int x := arr[0;
    }
}
"""
    expected = "Error on line 5 col 22: ;"
    assert Parser(source).parse() == expected


def test_094():
    """Test invalid keyword as identifier"""
    source = """
class Test {
    int class := 5;
    static void main() {}
}
"""
    expected = "Error on line 3 col 8: class"
    assert Parser(source).parse() == expected


def test_095():
    """Test missing expression in return statement"""
    source = """
class Test {
    int getValue() {
        return;
    }
    static void main() {}
}
"""
    expected = "Error on line 4 col 14: ;"
    assert Parser(source).parse() == expected


def test_096():
    """Test invalid assignment target"""
    source = """
class Test {
    static void main() {
        42 := 5;
    }
}
"""
    expected = "Error on line 4 col 11: :="
    assert Parser(source).parse() == expected


def test_097():
    """Test missing closing brace in array literal"""
    source = """
class Test {
    static void main() {
        int[3] arr := {1, 2, 3;
    }
}
"""
    expected = "Error on line 4 col 30: ;"
    assert Parser(source).parse() == expected


def test_098():
    """Test invalid operator combination"""
    source = """
class Test {
    static void main() {
        int x := 5 ++ 3;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_099():
    """Test complex array operations"""
    source = """
class ArrayOps {
    static void main() {
        int[3][4] matrix; 
        int[5] arr := {1, 2, 3, 4, 5};
        int sum := 0;
        int i;
        for i := 0 to 4 do {
            sum := sum + arr[i];
        }
    }
}
"""
    expected = "Error on line 4 col 14: ["
    assert Parser(source).parse() == expected


def test_100():
    """Test method chaining"""
    source = """
class ChainTest {
    ChainTest setValue(int v) { return this; }
    ChainTest setName(string n) { return this; }
    
    static void main() {
        ChainTest obj := new ChainTest();
        obj.setValue(42).setName("test");
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_101():
    """Test nil assignment"""
    source = """
class NilTest {
    static void main() {
        NilTest obj := nil;
        if obj == nil then {
            io.writeStrLn("object is nil");
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_102():
    """Test reference assignment"""
    source = """
class RefAssignTest {
    static void main() {
        int x := 10;
        int & ref := x;
        ref := 20;
        io.writeIntLn(x); 
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_103():
    """Test complex constructor calls"""
    source = """
class Complex {
    int real, imag;
    
    Complex() {
        this.real := 0;
        this.imag := 0;
    }
    
    Complex(int r; int i) {
        this.real := r;
        this.imag := i;
    }
    
    static void main() {
        Complex c1 := new Complex();
        Complex c2 := new Complex(3, 4);
        Complex c3 := new Complex(c2); 
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_104():
    """Test static vs instance access"""
    source = """
class AccessTest {
    int instanceVar := 10;
    static int staticVar := 20;
    
    void instanceMethod() {
        io.writeIntLn(this.instanceVar);
    }
    
    static void staticMethod() {
        io.writeIntLn(AccessTest.staticVar);
    }
    
    static void main() {
        AccessTest obj := new AccessTest();
        obj.instanceMethod();
        AccessTest.staticMethod();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_105():
    """Test type coercion expressions"""
    source = """
class CoercionTest {
    static void main() {
        int i := 5;
        float f := 3.14;
        float result := i + f;  # int should coerce to float
        i := 10;
        f := i;  # int should coerce to float
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_106():
    """Test boolean short-circuit evaluation"""
    source = """
class ShortCircuitTest {
    static boolean alwaysTrue() { return true; }
    static boolean alwaysFalse() { return false; }
    
    static void main() {
        boolean result1 := ShortCircuitTest.alwaysFalse() && ShortCircuitTest.alwaysTrue();
        boolean result2 := ShortCircuitTest.alwaysTrue() || ShortCircuitTest.alwaysFalse();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_107():
    """Test array of objects"""
    source = """
class Person {
    string name;
    int age;
}

class ArrayOfObjects {
    static void main() {
        Person[3] people;
        people[0] := new Person();
        people[1] := new Person();
        people[2] := new Person();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_108():
    """Test final variable initialization"""
    source = """
class FinalTest {
    final int CONSTANT; 
    final int VALID_CONSTANT := 42;
    
    static void main() {}
}
"""
    expected = "success"  
    assert Parser(source).parse() == expected


def test_109():
    """Test destructor syntax"""
    source = """
class DestructorTest {
    int value;
    
    DestructorTest() {
        this.value := 0;
    }
    
    ~DestructorTest() {
        io.writeStrLn("Destructor called");
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_110():
    """Test invalid destructor with parameters"""
    source = """
class InvalidDestructorTest {
    ~InvalidDestructorTest(int x) {
        io.writeStrLn("Invalid destructor");
    }
    
    static void main() {}
}
"""
    expected = "Error on line 3 col 27: int"
    assert Parser(source).parse() == expected


def test_111():
    """Test constructor overloading"""
    source = """
class OverloadTest {
    int value;
    
    OverloadTest() {
        this.value := 0;
    }
    
    OverloadTest(int v) {
        this.value := v;
    }
    
    OverloadTest(OverloadTest other) {
        this.value := other.value;
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_112():
    """Test reference return from method"""
    source = """
class RefReturnTest {
    int value;
    
    int & getValueRef() {
        return this.value;
    }
    
    static void main() {
        RefReturnTest obj := new RefReturnTest();
        int & ref := obj.getValueRef();
        ref := 42;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_113():
    """Test complex inheritance chain"""
    source = """
class A {
    int a;
    void methodA() {}
}

class B extends A {
    int b;
    void methodB() {}
}

class C extends B {
    int c;
    void methodC() {}
}

class Test {
    static void main() {
        C obj := new C();
        obj.methodA();
        obj.methodB();
        obj.methodC();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_114():
    """Test multiple parameter declarations with same type"""
    source = """
class MultiParamTest {
    void method(int a, b, c; float x, y; string s1, s2) {
        int sum := a + b + c;
        float product := x * y;
        string combined := s1 ^ s2;
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_115():
    """Test empty method body"""
    source = """
class EmptyMethodTest {
    void emptyMethod() {}
    int emptyGetter() {}
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_116():
    """Test void method with return statement"""
    source = """
class VoidReturnTest {
    void voidMethod() {
        io.writeStrLn("before return");
        return 0;
        io.writeStrLn("after return");
    }
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_117():
    """Test array initialization with mixed expressions"""
    source = """
class ArrayInitTest {
    static void main() {
        int x := 5;
        int[5] arr := {1, x, 2 + 3, x * 2, 10};
    }
}
"""
    expected = "Error on line 5 col 26: x"
    assert Parser(source).parse() == expected

def test_118():
    """Test unary expressions"""
    source = """
class UnaryTest {
    static void main() {
        int positive := +42;
        int negative := -42;
        boolean notTrue := !true;
        boolean notFalse := !false;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_119():
    """Test parenthesized expressions"""
    source = """
class ParenTest {
    static void main() {
        int result := (5 + 3) * (10 - 2);
        boolean complex := ((true && false) || (true && true)) && (!false);
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_120():
    """Test assignment to array elements"""
    source = """
class ArrayAssignTest {
    static void main() {
        int[5] arr := {1, 2, 3, 4, 5};
        arr[0] := 10;
        arr[1] := arr[0] + 5;
        arr[arr[0] - 10] := 100;  # Complex index expression
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_121():
    """Test assignment to object members"""
    source = """
class MemberAssignTest {
    int value;
    static int staticValue;
    
    static void main() {
        MemberAssignTest obj := new MemberAssignTest();
        obj.value := 42;
        MemberAssignTest.staticValue := 100;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_122():
    """Test method calls as expressions"""
    source = """
class MethodExprTest {
    int getValue() { return 0; }
    static int getStaticValue() { return 100; }
    
    static void main() {
        MethodExprTest obj := new MethodExprTest();
        int sum := obj.getValue() + MethodExprTest.getStaticValue();
        boolean flag := obj.getValue() > 0;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_123():
    """Test object creation in expressions"""
    source = """
class CreateExprTest {
    int value;
    
    CreateExprTest(int v) {
        this.value := v;
    }
    
    int getValue() { return this.value; }
    
    static void main() {
        int result := new CreateExprTest(42).getValue();
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

def test_124():
    """Test integer division operator"""
    source = """
class IntDivTest {
    static void main() {
        int a := 17;
        int b := 5;
        int quotient := a \\ b;  # Should be 3
        int remainder := a % b;  # Should be 2
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_125():
    """Test empty statements and blocks"""
    source = """
class EmptyTest {
    static void main() {
        ;  # Empty statement
        {  # Empty block
        }
        if true then {
        }
        for i := 1 to 5 do {
        }
    }
}
"""
    expected = "Error on line 4 col 8: ;"
    assert Parser(source).parse() == expected


def test_126():
    """Test class with only constructors and destructors"""
    source = """
class LifecycleTest {
    int value;
    
    LifecycleTest() {
        this.value := 0;
    }
    
    LifecycleTest(int v) {
        this.value := v;
    }
    
    ~LifecycleTest() {
        io.writeStrLn("Destroyed");
    }
}

class Test {
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_127():
    """Test reference to reference"""
    source = """
class RefRefTest {
    int & & doubleRef; 
    
    static void main() {}
}
"""
    expected = "Error on line 3 col 10: &"
    assert Parser(source).parse() == expected


def test_128():
    """Test array of references"""
    source = """
class ArrayRefTest {
    static void main() {
        int x := 10, y := 20, z := 30;
        int & refs[3]; 
    }
}
"""
    expected = "Error on line 5 col 18: ["
    assert Parser(source).parse() == expected


def test_129():
    """Test void as parameter type"""
    source = """
class VoidParamTest {
    void method(void param) {} 
    
    static void main() {}
}
"""
    expected = "Error on line 3 col 16: void"
    assert Parser(source).parse() == expected


def test_130():
    """Test void as array element type"""
    source = """
class VoidArrayTest {
    void[5] voidArray; 
    
    static void main() {}
}
"""
    expected = "Error on line 3 col 8: ["
    assert Parser(source).parse() == expected


def test_131():
    """Test multiple inheritance"""
    source = """
class A {}
class B {}
class C extends A, B {} 
"""
    expected = "Error on line 4 col 17: ,"
    assert Parser(source).parse() == expected


def test_132():
    """Test string escape sequences"""
    source = """
class EscapeTest {
    static void main() {
        string backspace := "Hello\\bWorld";
        string formfeed := "Hello\\fWorld";
        string carriageReturn := "Hello\\rWorld";
        string newline := "Hello\\nWorld";
        string tab := "Hello\\tWorld";
        string quote := "Hello\\"World\\"";
        string backslash := "Hello\\\\World";
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_133():
    """Test nested class access"""
    source = """
class Outer {
    class Inner {  
        int value;
    }
    
    static void main() {}
}
"""
    expected = "Error on line 3 col 4: class"
    assert Parser(source).parse() == expected


def test_134():
    """Test method with no parameters"""
    source = """
class NoParamTest {
    void noParams() {
        io.writeStrLn("No parameters");
    }
    
    int getConstant() {
        return 0;
    }
    
    static void main() {
        NoParamTest obj := new NoParamTest();
        obj.noParams();
        int value := obj.getConstant();
    }
}
"""
    expected = "Error on line 14 col 8: int"
    assert Parser(source).parse() == expected

def test_135():
    """Test array literal type mismatch"""
    source = """
class ArrayMismatchTest {
    static void main() {
        int[3] mixedArray := {1, 2.5, 3};
    }
}
"""
    expected = "success"  
    assert Parser(source).parse() == expected


def test_136():
    """Test break and continue outside loop (parser should accept)"""
    source = """
class BreakContinueTest {
    static void main() {
        break;     
        continue;  
    }
}
"""
    expected = "success"  
    assert Parser(source).parse() == expected

def test_137():
    """Test assignment to final variable (parser should accept)"""
    source = """
class FinalAssignTest {
    final int constant := 42;
    
    void method() {
        this.constant := 100; 
    }
    
    static void main() {}
}
"""
    expected = "success" 
    assert Parser(source).parse() == expected


def test_138():
    """Test access to private members (parser should accept)"""
    source = """
class AccessTest {
    int privateVar;  # No explicit private keyword in OPLang
    
    static void main() {
        AccessTest obj := new AccessTest();
        obj.privateVar := 42;  # Should be valid in OPLang
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_139():
    """Test method overloading (parser should accept)"""
    source = """
class OverloadTest {
    void method() {}
    void method(int x) {}  
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_140():
    """Test circular inheritance (parser should accept)"""
    source = """
class A extends B {}
class B extends A {}  # Circular inheritance - semantic analysis will catch

class Test {
    static void main() {}
}
"""
    expected = "success" 
    assert Parser(source).parse() == expected


def test_141():
    """Test very long identifier"""
    source = """
class Test {
    int veryLongIdentifierNameThatGoesOnAndOnAndOnAndOnAndOnAndOnAndOnAndOnAndOnAndOnAndOnAndOn;
    
    static void main() {}
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_142():
    """Test all keywords as method names (should fail)"""
    source = """
class KeywordTest {
    void boolean() {}  # Should fail - boolean is a keyword
    
    static void main() {}
}
"""
    expected = "Error on line 3 col 9: boolean"
    assert Parser(source).parse() == expected

def test_143():
    """Test maximum nesting levels"""
    source = """
class NestingTest {
    static void main() {
        {
            {
                {
                    {
                        {
                            int deeplyNested := 42;
                        }
                    }
                }
            }
        }
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_144():
    """Test very large integer literal"""
    source = """
class LargeIntTest {
    static void main() {
        int huge := 999999999999999999999999999;
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_145():
    """Test empty string literal"""
    source = """
class EmptyStringTest {
    static void main() {
        string empty := "";
    }
}
"""
    expected = "success"
    assert Parser(source).parse() == expected

