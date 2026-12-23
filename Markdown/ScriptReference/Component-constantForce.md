---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-constantForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-constantForce.html"
source_sha256: a0953ef53d18d0347daa42117df8c650b2edfbcad331d2bae435307333beda59
---

**Removed**

# [Component](Component.md).constantForce

## Declaration

```csharp
Obsolete 

public Component constantForce;
```

### Description

The [ConstantForce](ConstantForce.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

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
