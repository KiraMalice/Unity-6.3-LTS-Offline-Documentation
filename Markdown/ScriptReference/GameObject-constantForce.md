---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-constantForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-constantForce.html"
source_sha256: f5b175879c624dd43a6c66abd6748eea1ddf129d00d366c0679184d204108aa9
---

**Removed**

# [GameObject](GameObject.md).constantForce

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 

public Component constantForce;
```

### Description

The [ConstantForce](ConstantForce.md) attached to this GameObject (Read Only). (Null if there is none attached).

Obsolete. Use GetComponent<ConstantForce>() instead.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<ConstantForce>().relativeForce = new Vector3(0, 0, 1);
    }
}
```
