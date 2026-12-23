---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-rigidbody.html"
source_sha256: f0abef7225663ed76fbd5f4544c81a37db7bb5a7caaff53fc552c31cdc483b23
---

**Removed**

# [Component](Component.md).rigidbody

## Declaration

```csharp
Obsolete 

public Component rigidbody;
```

### Description

The [Rigidbody](Rigidbody.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Rigidbody>().AddForce(1, 1, 1);
    }
}
```
