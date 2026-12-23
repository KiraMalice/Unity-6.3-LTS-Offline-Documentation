---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.GetRayIntersectionAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.GetRayIntersectionAll.html"
source_sha256: a55a9282da948f92d06abe671b3d4af81c6e193789a90109be575aa543cf2c79
---

# [Physics2D](Physics2D.md).GetRayIntersectionAll

## Declaration

```csharp
public static RaycastHit2D[] GetRayIntersectionAll(Ray ray,
float distance,
int layerMask = DefaultRaycastLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The 3D ray defining origin and direction to test. |
| distance | The maximum distance over which to cast the ray. |
| layerMask | The LayerMask filter used to select which layers to detect Colliders for. |

### Returns

**RaycastHit2D[]**
The ray intersection results.

### Description

Cast a 3D ray against the 2D Colliders in the Scene.

This function acts as a 3D "ray cast" but specifically designed to detect 2D Colliders. It achieved this by projecting the 3D ray into 2D space and then performs the 2D intersection test, ordering the results by the Z direction of the original 3D ray.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.
