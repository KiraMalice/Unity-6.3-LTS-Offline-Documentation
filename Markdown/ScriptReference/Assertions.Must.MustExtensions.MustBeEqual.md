---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustBeEqual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustBeEqual.html"
source_sha256: 24c7f57770b7c75bd0ee2b80d5086275eaebb1fcd181d37231ef4c3b3315cb7d
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustBeEqual

## Declaration

```csharp
Obsolete 


public static void MustBeEqual(T actual,
T expected);
```

## Declaration

```csharp
Obsolete 


public static void MustBeEqual(T actual,
T expected,
string message);
```

### Description

An extension method for [Assert.AreEqual](Assertions.Assert.AreEqual.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    void Update()
    {
        //Make sure the Game Object is always tagged as "Player"
        gameObject.tag.MustBeEqual("Player");
    }
}
```
