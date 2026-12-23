---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.CapsuleCastAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.CapsuleCastAll.html"
source_sha256: b06134139265e8dd36eebc605997f1671328924c8d4280cc17f1c374e563c9f7
---

# [Physics2D](Physics2D.md).CapsuleCastAll

## Declaration

```csharp
public static RaycastHit2D[] CapsuleCastAll(Vector2 origin,
Vector2 size,
CapsuleDirection2D capsuleDirection,
float angle,
Vector2 direction,
float distance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
float minDepth = -Mathf.Infinity,
float maxDepth = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The point in 2D space where the capsule originates. |
| size | The size of the capsule. |
| capsuleDirection | The direction of the capsule. |
| angle | The angle of the capsule (in degrees). |
| direction | Vector representing the direction to cast the capsule. |
| distance | The maximum distance over which to cast the capsule. |
| layerMask | Filter to detect Colliders only on certain layers. |
| minDepth | Only include objects with a Z coordinate (depth) greater than this value. |
| maxDepth | Only include objects with a Z coordinate (depth) less than this value. |

### Returns

**RaycastHit2D[]**
The cast results returned.

### Description

Casts a capsule against Colliders in the Scene, returning all Colliders that contact with it.

A *CapsuleCast* is conceptually like dragging a capsule through the Scene in a particular direction. Any object making contact with the capsule can be detected and reported.  
  
This function is similar to the [CapsuleCast](Physics2D.CapsuleCast.md) function but instead of detecting just the first Collider that is hit, an array of all Colliders along the path of the capsule is returned. The Colliders in the array are sorted in order of distance from the origin point. The *layerMask* can be used to detect objects selectively only on certain layers (this allows you to apply the detection only to enemy characters, for example).  
  
The returned [RaycastHit2D](RaycastHit2D.md) returns both the point and normal of the contact where the capsule would touch the Collider. It also returns the centroid where the capsule would be positioned for it to contact at that point.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.  
  
Additional resources: [ContactFilter2D](ContactFilter2D.md), [LayerMask](LayerMask.md) class, [RaycastHit2D](RaycastHit2D.md) class, [CapsuleCast](Physics2D.CapsuleCast.md), [DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md), [IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md), [raycastsHitTriggers](Physics2D-raycastsHitTriggers.md).
