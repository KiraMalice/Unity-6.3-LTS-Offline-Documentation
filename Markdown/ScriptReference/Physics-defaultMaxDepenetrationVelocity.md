---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-defaultMaxDepenetrationVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-defaultMaxDepenetrationVelocity.html"
source_sha256: 224e4a3d43ec3b3a051dbb7910e4ae763550bea699290c258471ac480178561d
---

# [Physics](Physics.md).defaultMaxDepenetrationVelocity

## Declaration

```csharp
public static float defaultMaxDepenetrationVelocity;
```

### Description

The maximum default velocity needed to move a Rigidbody's collider out of another collider's surface penetration. Must be positive.

This value is usually changed in `Edit->Project Settings->Physics->Settings->Game Object` inspector instead of from scripts.  
  
**Note:** Very large values can introduce instability during collision detection; too small values might cause the collider depenetration to fail.  
  
You can also set a maximum depenetration velocity for individual Rigidbodies via [Rigidbody.maxDepenetrationVelocity](Rigidbody-maxDepenetrationVelocity.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // By default defaultMaxDepenetrationVelocity has a value of 10.0f
        Physics.defaultMaxDepenetrationVelocity = 5.0f;
    }
}
```
