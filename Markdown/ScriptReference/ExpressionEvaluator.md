---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ExpressionEvaluator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ExpressionEvaluator.html"
source_sha256: 5a5c483d68b01a5ee117abd2a975727035e3dc83c008847cc5626b29e3e20984
---

# ExpressionEvaluator

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Evaluates simple math expressions; supports int / float and operators: + - \* / % ^ ( ).

This class has a single generic static method [Evaluate](ExpressionEvaluator.Evaluate.md), that evaluates a mathematical expression and returns
the result.  
  
Supported number types are: `int`, `float`, `long`, `double`.  
  
The expressions that can be evaluated support:

- arithmetic operators `a+b`, `a-b`, `a*b`, `a/b`,
- power (`a^b`) and modulo (`a%b`) operators,
- parentheses,
- math functions `sqrt(a)`, `floor(a)`, `ceil(a)`, `round(a)`,
- trigonometic functions `cos(a)`, `sin(a)`, `tan(a)` (argument expressed in radians), and a constant `pi`.

```csharp
using UnityEditor;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    [MenuItem("Example/Int Expression")]
    public static void IntExample()
    {
        ExpressionEvaluator.Evaluate("2+3", out int result);
        // prints 5
        Debug.Log(result);
    }

    [MenuItem("Example/Float Expression")]
    public static void FloatExample()
    {
        ExpressionEvaluator.Evaluate("sqrt(cos(pi/3))", out float result);
        // prints 0.7071068
        Debug.Log(result);
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [Evaluate](ExpressionEvaluator.Evaluate.md) | Evaluates a math expression and returns the result. |
