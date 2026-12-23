---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustBeTrue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustBeTrue.html"
source_sha256: 67d5669695f2c21ca481de6a8a4ce37fc6f22e795a662cb51bfc14d422d6550b
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustBeTrue

## Declaration

```csharp
Obsolete 


public static void MustBeTrue(bool value);
```

## Declaration

```csharp
Obsolete 


public static void MustBeTrue(bool value,
string message);
```

### Description

An extension method for [Assert.IsTrue](Assertions.Assert.IsTrue.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    void Update()
    {
        //Make sure the Game Object is always in active state
        gameObject.activeSelf.MustBeTrue();
    }
}
```
