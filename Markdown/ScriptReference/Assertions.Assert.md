---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.html"
source_sha256: 1a82623cf889f4b88d20decef4c395cf0451a54d84654a49dfbb5d0c457cefbc
---

# Assert

class in
UnityEngine.Assertions

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The Assert class contains assertion methods for setting invariants in the code.

All method calls will be conditionally included only in a development
build, unless specified explicitly. See [BuildOptions.ForceEnableAssertions](BuildOptions.ForceEnableAssertions.md).
The inclusion of an assertion is controlled by the `UNITY_ASSERTIONS` define.  
  
 Assert throws exceptions whenever an assertion fails.  
  
 If a debugger is attached to the project (System.Diagnostics.Debugger.IsAttached is true),
[AssertionException](Assertions.AssertionException.md) is thrown to pause the execution and
invoke the debugger.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    public int health;
    public GameObject go;

    void Update()
    {
        // You expect the health never to be equal to zero
        Assert.AreNotEqual(0, health);

        // The referenced GameObject should be always (in every frame) be active
        Assert.IsTrue(go.activeInHierarchy);
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [AreApproximatelyEqual](Assertions.Assert.AreApproximatelyEqual.md) | Assert the values are approximately equal. |
| [AreEqual](Assertions.Assert.AreEqual.md) | Assert that the values are equal. |
| [AreNotApproximatelyEqual](Assertions.Assert.AreNotApproximatelyEqual.md) | Asserts that the values are approximately not equal. |
| [AreNotEqual](Assertions.Assert.AreNotEqual.md) | Assert that the values are not equal. |
| [IsFalse](Assertions.Assert.IsFalse.md) | Return true when the condition is false. Otherwise return false. |
| [IsNotNull](Assertions.Assert.IsNotNull.md) | Assert that the value is not null. |
| [IsNull](Assertions.Assert.IsNull.md) | Assert the value is null. |
| [IsTrue](Assertions.Assert.IsTrue.md) | Asserts that the condition is true. |
