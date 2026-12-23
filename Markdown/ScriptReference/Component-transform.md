---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-transform.html"
source_sha256: 02477eea5412add8bc0784f56eb7d24513a69b20393b5db575700b11eb249fde
---

# [Component](Component.md).transform

## Declaration

```csharp
public Transform transform;
```

### Description

The [Transform](Transform.md) attached to this [GameObject](GameObject.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        transform.Translate(1, 1, 1);
    }
}
```
