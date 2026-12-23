---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds.IntersectRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds.IntersectRay.html"
source_sha256: 08297a2ecfeb487462ba3846d52c277b8e7b98bfd3ab25f108c6ffde7a5f99a1
---

# [Bounds](Bounds.md).IntersectRay

## Declaration

```csharp
public bool IntersectRay(Ray ray);
```

### Description

Does `ray` intersect this bounding box?

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Function to detect if a ray (representing a beam weapon, say)
    // makes contact with the collider's bounds.

    Collider myCollider;

    void Start()
    {
        // Store a reference to the collider once at startup.
        myCollider = GetComponent<Collider>();
    }

    bool DetectHit(Ray ray)
    {
        return myCollider.bounds.IntersectRay(ray);
    }
}
```

---

## Declaration

```csharp
public bool IntersectRay(Ray ray,
out float distance);
```

### Description

Does `ray` intersect this bounding box?

When the function returns true, the distance to the ray's origin will be returned in the `distance` parameter.
