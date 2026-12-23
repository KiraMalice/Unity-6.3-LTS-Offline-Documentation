---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Scripting.RequireDerivedAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Scripting.RequireDerivedAttribute.html"
source_sha256: 7b39df7ea88dd160f02d30e713e01c54f9febab9527d8ee3b447ca02064a8e9f
---

# RequireDerivedAttribute

class in
UnityEngine.Scripting

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

When the type is marked, all types derived from that type will also be marked.

```csharp
using System;
using UnityEngine;
using UnityEngine.Scripting;

public class NewBehaviourScript : MonoBehaviour
{
    void Start()
    {
        new Foo();
    }
}

[RequireDerived]
class Foo {}

// UnusedFoo is not used, however, it will survive managed code stripping due to Foo having the [RequireDerived] attribute.
class UnusedFoo : Foo
{
    // Note that unused members of UnusedFoo will still be removed by managed code stripping
    public static void UnusedMethod() {}
}


// Bar is not used so it will be removed by managed code stripping
[RequireDerived]
class Bar {}

// Because Bar is not used, the [RequireDerived] attribute on Bar has no impact.  UnusedBar will also be removed.
class UnusedBar : Bar {}
```
