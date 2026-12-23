---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Ray.GetPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Ray.GetPoint.html"
source_sha256: 24ab4039e473878a1f88419fe44005675e85ab723a207ce58b4bc2078efaf5c2
---

# [Ray](Ray.md).GetPoint

## Declaration

```csharp
public Vector3 GetPoint(float distance);
```

### Description

Returns a point at `distance` units along the ray.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Ray r = new Ray();
        print(r.GetPoint(10)); // a point 10 units along the ray
    }
}
```
