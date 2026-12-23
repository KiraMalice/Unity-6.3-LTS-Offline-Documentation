---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-rigidbody.html"
source_sha256: 40122ff46186408c26059c2c3b80c4915edf43884e257aa608c1fe5d3aa8195c
---

**Removed**

# [GameObject](GameObject.md).rigidbody

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 

public Component rigidbody;
```

### Description

The [Rigidbody](Rigidbody.md) attached to this GameObject (Read Only). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        gameObject.GetComponent<Rigidbody>().AddForce(0, 0, 1);
    }
}
```
