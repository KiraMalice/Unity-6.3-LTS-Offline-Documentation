---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-collider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-collider.html"
source_sha256: 0b3a7a569b26246fb104a648416d88c4845375e6089216fa7cee1c5a37b8d950
---

**Removed**

# [GameObject](GameObject.md).collider

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 

public Component collider;
```

### Description

The [Collider](Collider.md) attached to this GameObject (Read Only). (Null if there is none attached).

Obsolete. Use GetComponent<Collider>() instead.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Collider>().material.dynamicFriction = 1f;
    }
}
```
