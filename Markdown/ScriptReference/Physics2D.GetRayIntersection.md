---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.GetRayIntersection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.GetRayIntersection.html"
source_sha256: 29f2d1c827813512a7e086d1f0fb995259526840173b43ee90d4cf7fc1482f76
---

# [Physics2D](Physics2D.md).GetRayIntersection

## Declaration

```csharp
public static int GetRayIntersection(Ray ray,
float distance,
List<RaycastHit2D> results,
int layerMask = Physics2D.DefaultRaycastLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The 3D ray defining origin and direction to test. |
| distance | The maximum distance over which to cast the ray. |
| results | The list to receive the results. |
| layerMask | The LayerMask filter used to select which layers to detect Colliders for. |

### Returns

**int**
The number of RaycastHit2D results returned.

### Description

Cast a 3D ray against the 2D Colliders in the Scene.

This function acts as a 3D "ray cast" but specifically designed to detect 2D Colliders. It achieved this by projecting the 3D ray into 2D space and then performs the 2D intersection test, ordering the results by the Z direction of the original 3D ray.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.

---

## Declaration

```csharp
public static RaycastHit2D GetRayIntersection(Ray ray,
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

**RaycastHit2D**
The ray intersection result.

### Description

Cast a 3D ray against the 2D Colliders in the Scene.

This function acts as a 3D "ray cast" but specifically designed to detect 2D Colliders. It achieved this by projecting the 3D ray into 2D space and then performs the 2D intersection test, ordering the results by the Z direction of the original 3D ray.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.
