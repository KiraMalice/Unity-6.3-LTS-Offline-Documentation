---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.OverlapBoxAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.OverlapBoxAll.html"
source_sha256: 3a148246acb47122264ddb54478d038c1bc0b426a0065a8da68a78b9065a2f8f
---

# [Physics2D](Physics2D.md).OverlapBoxAll

## Declaration

```csharp
public static Collider2D[] OverlapBoxAll(Vector2 point,
Vector2 size,
float angle,
int layerMask = DefaultRaycastLayers,
float minDepth = -Mathf.Infinity,
float maxDepth = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the box. |
| size | The size of the box. |
| angle | The angle of the box. |
| layerMask | Filter to check objects only on specific layers. |
| minDepth | Only include objects with a Z coordinate (depth) greater than this value. |
| maxDepth | Only include objects with a Z coordinate (depth) less than this value. |

### Returns

**Collider2D[]**
The cast results returned.

### Description

Get a list of all Colliders that fall within a box area.

This function is similar to [OverlapBox](Physics2D.OverlapBox.md) except that all Colliders that fall within the box are returned. The Colliders in the returned array are sorted in order of increasing Z coordinate. An empty array is returned if there are no Colliders within the box.  
  
Note that this function will allocate memory for the returned Collider2D array.  
  
Additional resources: [OverlapBox](Physics2D.OverlapBox.md).
