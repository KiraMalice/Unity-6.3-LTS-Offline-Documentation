---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustBeFalse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustBeFalse.html"
source_sha256: 03508161e973ab2c7e59f4f39a47a073852fcfeea56cc7ff63641ffe6f8ce86a
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustBeFalse

## Declaration

```csharp
Obsolete 


public static void MustBeFalse(bool value);
```

## Declaration

```csharp
Obsolete 


public static void MustBeFalse(bool value,
string message);
```

### Description

An extension method for [Assert.IsFalse](Assertions.Assert.IsFalse.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    GameObject go;
    void Update()
    {
        //Make sure the Game Object is never in active state
        go.activeSelf.MustBeFalse();
    }
}
```
