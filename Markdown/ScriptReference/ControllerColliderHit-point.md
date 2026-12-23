---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-point.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-point.html"
source_sha256: 9b5c7d0c536c60a064f289dd1c9d42ae636660625beb16677a4768e23a6be8af
---

# [ControllerColliderHit](ControllerColliderHit.md).point

## Declaration

```csharp
public Vector3 point;
```

### Description

The impact point in world space.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        // print the impact point
        Debug.Log("I impacted at: " + hit.point);
    }
}
```
