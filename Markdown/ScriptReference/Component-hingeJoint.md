---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-hingeJoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-hingeJoint.html"
source_sha256: c3a50b98ba4d2d16db96ee71ee6136171b3075840422b2d9abe77b74e00be957
---

**Removed**

# [Component](Component.md).hingeJoint

## Declaration

```csharp
Obsolete 

public Component hingeJoint;
```

### Description

The [HingeJoint](HingeJoint.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        print(GetComponent<HingeJoint>().motor.targetVelocity);
    }
}
```
