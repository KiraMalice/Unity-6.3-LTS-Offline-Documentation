---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-collider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-collider.html"
source_sha256: 59d30265639ae137070b6c8401edfc725610b7a6587578f435b87241a8217282
---

**Removed**

# [Component](Component.md).collider

## Declaration

```csharp
Obsolete 

public Component collider;
```

### Description

The [Collider](Collider.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Collider>().material.dynamicFriction = 1;
    }
}
```
