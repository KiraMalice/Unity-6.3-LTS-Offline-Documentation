---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustNotBeEqual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustNotBeEqual.html"
source_sha256: d494328a7797c3481dc715af284ac56856f7bf21c253e0e9cd70e0f118744f7a
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustNotBeEqual

## Declaration

```csharp
Obsolete 


public static void MustNotBeEqual(T actual,
T expected);
```

## Declaration

```csharp
Obsolete 


public static void MustNotBeEqual(T actual,
T expected,
string message);
```

### Description

An extension method for [Assert.AreNotEqual](Assertions.Assert.AreNotEqual.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    void Update()
    {
        //Make sure the Game Object's layer is never set to 0
        gameObject.layer.MustNotBeEqual(0);
    }
}
```
