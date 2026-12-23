---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.OverlapAreaAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.OverlapAreaAll.html"
source_sha256: fbdba6aa100eca7b9e2f336de65f2390432c698d4dde413d9c13103270b07e53
---

# [Physics2D](Physics2D.md).OverlapAreaAll

## Declaration

```csharp
public static Collider2D[] OverlapAreaAll(Vector2 pointA,
Vector2 pointB,
int layerMask = DefaultRaycastLayers,
float minDepth = -Mathf.Infinity,
float maxDepth = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pointA | One corner of the rectangle. |
| pointB | Diagonally opposite the point A corner of the rectangle. |
| layerMask | Filter to check objects only on specific layers. |
| minDepth | Only include objects with a Z coordinate (depth) greater than or equal to this value. |
| maxDepth | Only include objects with a Z coordinate (depth) less than or equal to this value. |

### Returns

**Collider2D[]**
The cast results returned.

### Description

Get a list of all Colliders that fall within a rectangular area.

This function is similar to [OverlapArea](Physics2D.OverlapArea.md) except that all Colliders that fall within the area are returned. The Colliders in the returned array are sorted in order of increasing Z coordinate. An empty array is returned if there are no Colliders within the area.  
  
Note that this function will allocate memory for the returned Collider2D array.  
  
Additional resources: [OverlapArea](Physics2D.OverlapArea.md).
