---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.MustNotBeNull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.MustNotBeNull.html"
source_sha256: c0aded83223822c279d0ffe7ca81a9f8756990daff28bd12bf10332bb75e46d1
---

**Method group is Obsolete**

# [MustExtensions](Assertions.Must.MustExtensions.md).MustNotBeNull

## Declaration

```csharp
Obsolete 


public static void MustNotBeNull(T expected);
```

## Declaration

```csharp
Obsolete 


public static void MustNotBeNull(T expected,
string message);
```

### Description

An extension method for Assertions.Assert.AreNotNull.

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class AssertionExampleClass : MonoBehaviour
{
    MyClass myClassReference;
    void Update()
    {
        //Make sure the myClassReference reference is set
        myClassReference.MustNotBeNull();
    }
}

public class MyClass {}
```
