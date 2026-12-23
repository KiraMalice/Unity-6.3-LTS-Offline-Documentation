---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.OverlapCapsuleAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.OverlapCapsuleAll.html"
source_sha256: edb75a385d880ad8683479b67fc818c2dd59af3c52eda9ae0f695f1e3a97db65
---

# [Physics2D](Physics2D.md).OverlapCapsuleAll

## Declaration

```csharp
public static Collider2D[] OverlapCapsuleAll(Vector2 point,
Vector2 size,
CapsuleDirection2D direction,
float angle,
int layerMask = DefaultRaycastLayers,
float minDepth = -Mathf.Infinity,
float maxDepth = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the capsule. |
| size | The size of the capsule. |
| direction | The direction of the capsule. |
| angle | The angle of the capsule. |
| layerMask | Filter to check objects only on specific layers. |
| minDepth | Only include objects with a Z coordinate (depth) greater than this value. |
| maxDepth | Only include objects with a Z coordinate (depth) less than this value. |

### Returns

**Collider2D[]**
The cast results returned.

### Description

Get a list of all Colliders that fall within a capsule area.

This function is similar to [OverlapCapsule](Physics2D.OverlapCapsule.md) except that all Colliders that fall within the capsule are returned. The Colliders in the returned array are sorted in order of increasing Z coordinate. An empty array is returned if there are no Colliders within the box.  
  
Note that this function will allocate memory for the returned Collider2D array.  
  
Additional resources: [OverlapCapsule](Physics2D.OverlapCapsule.md).
