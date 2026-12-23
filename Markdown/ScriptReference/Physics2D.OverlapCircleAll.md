---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.OverlapCircleAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.OverlapCircleAll.html"
source_sha256: 271f205d78b5a6be9aba0521aa82881d4499e977896ecc97dbe55d973960d867
---

# [Physics2D](Physics2D.md).OverlapCircleAll

## Declaration

```csharp
public static Collider2D[] OverlapCircleAll(Vector2 point,
float radius,
int layerMask = DefaultRaycastLayers,
float minDepth = -Mathf.Infinity,
float maxDepth = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the circle. |
| radius | The radius of the circle. |
| layerMask | Filter to check objects only on specified layers. |
| minDepth | Only include objects with a Z coordinate (depth) greater than or equal to this value. |
| maxDepth | Only include objects with a Z coordinate (depth) less than or equal to this value. |

### Returns

**Collider2D[]**
The cast results.

### Description

Get a list of all Colliders that fall within a circular area.

This function is similar to [OverlapCircle](Physics2D.OverlapCircle.md) except that all Colliders that fall within the circle are returned. The Colliders in the returned array are sorted in order of increasing Z coordinate. An empty array is returned if there are no Colliders within the circle.  
  
Note that this function will allocate memory for the returned Collider2D array. You can use [Physics2D](Physics2D.Physics2D.md).OverlapCircle to avoid this overhead if you need to make the check frequently.  
  
Additional resources: [OverlapCircle](Physics2D.OverlapCircle.md).
