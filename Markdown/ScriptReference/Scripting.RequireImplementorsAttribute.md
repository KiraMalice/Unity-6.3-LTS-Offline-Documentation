---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Scripting.RequireImplementorsAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Scripting.RequireImplementorsAttribute.html"
source_sha256: ba94803379444c593b2352e1f1fee4c89f3a8cf4f8dbd5e5f1155df2d1f8c663
---

# RequireImplementorsAttribute

class in
UnityEngine.Scripting

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

When the interface type is marked, all types implementing that interface will be marked.

```csharp
using System;
using UnityEngine;
using UnityEngine.Scripting;

public class NewBehaviourScript : MonoBehaviour
{
    void Start()
    {
        IFoo ifoo = new Foo();
    }
}

[RequireImplementors]
interface IFoo {}

class Foo : IFoo {}

// UnusedFoo is not used, however, it will survive managed code stripping due to IFoo having the [RequireImplementors] attribute.
class UnusedFoo : IFoo
{
    // Note that unused members of UnusedFoo will still be removed by managed code stripping
    public static void UnusedMethod() {}
}

// IBar is not used so it will be removed by managed code stripping
[RequireImplementors]
interface IBar {}

// Because IBar is not used, the [RequireImplementors] attribute on IBar has no impact.  UnusedBar will also be removed.
class UnusedBar : IBar {}
```
