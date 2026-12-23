---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustBeNull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustBeNull.html"
source_sha256: f51b5e0b3b96c6d19c3a227715be0dc62497b05caf5b1726c956aaf799bd0832
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustBeNull

## Declaration

```csharp
Obsolete 


public static void MustBeNull(T expected);
```

## Declaration

```csharp
Obsolete 


public static void MustBeNull(T expected,
string message);
```

### Description

An extension method for [Assert.IsNull](Assertions.Assert.IsNull.md).

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    MyClass myClassReference;
    void Update()
    {
        //Make sure the myClassReference reference is never set
        myClassReference.MustBeNull();
    }
}

public class MyClass {}
```
