---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D.GetRayIntersection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D.GetRayIntersection.html"
source_sha256: 8919e439ae2246823e9e844200a3dd4c67a8e7991fb69ae53a5f0b1dfb49ad75
---

# [PhysicsScene2D](PhysicsScene2D.md).GetRayIntersection

## Declaration

```csharp
public RaycastHit2D GetRayIntersection(Ray ray,
float distance,
int layerMask = Physics2D.DefaultRaycastLayers);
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

---

## Declaration

```csharp
public int GetRayIntersection(Ray ray,
float distance,
List<RaycastHit2D> results,
int layerMask = Physics2D.DefaultRaycastLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The 3D ray defining origin and direction to test. |
| distance | The maximum distance over which to cast the ray. |
| results | The list to receieve results. |
| layerMask | The LayerMask filter used to select which layers to detect Colliders for. |

### Returns

**int**
The number of RaycastHit2D results returned.

### Description

Cast a 3D ray against the 2D Colliders in the Scene.

This function acts as a 3D "ray cast" but specifically designed to detect 2D Colliders. It achieved this by projecting the 3D ray into 2D space and then performs the 2D intersection test, ordering the results by the Z direction of the original 3D ray.

---

## Declaration

```csharp
public int GetRayIntersection(Ray ray,
float distance,
RaycastHit2D[] results,
int layerMask = Physics2D.DefaultRaycastLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The 3D ray defining origin and direction to test. |
| distance | The maximum distance over which to cast the ray. |
| results | The array to receive results. The size of the array determines the maximum number of results that can be returned. |
| layerMask | The LayerMask filter used to select which layers to detect Colliders for. |

### Returns

**int**
The number of RaycastHit2D results returned.

### Description

Cast a 3D ray against the 2D Colliders in the Scene.

This function acts as a 3D "ray cast" but specifically designed to detect 2D Colliders. It achieved this by projecting the 3D ray into 2D space and then performs the 2D intersection test, ordering the results by the Z direction of the original 3D ray.
