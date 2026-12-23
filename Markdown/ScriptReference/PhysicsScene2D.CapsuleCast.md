---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D.CapsuleCast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D.CapsuleCast.html"
source_sha256: b148ffb36a4fdc06cd91b035e578462e64695d4f73b930289f722de3ec131387
---

# [PhysicsScene2D](PhysicsScene2D.md).CapsuleCast

## Declaration

```csharp
public RaycastHit2D CapsuleCast(Vector2 origin,
Vector2 size,
CapsuleDirection2D capsuleDirection,
float angle,
Vector2 direction,
float distance,
int layerMask = Physics2D.DefaultRaycastLayers);
```

## Declaration

```csharp
public RaycastHit2D CapsuleCast(Vector2 origin,
Vector2 size,
CapsuleDirection2D capsuleDirection,
float angle,
Vector2 direction,
float distance,
ContactFilter2D contactFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The point in 2D space where the capsule originates. |
| size | The size of the capsule. |
| capsuleDirection | The direction of the capsule. |
| angle | The angle of the capsule (in degrees). |
| direction | Vector representing the direction to cast the capsule. |
| distance | Maximum distance over which to cast the capsule. |
| layerMask | The filter used to detect Colliders only on certain layers. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |

### Returns

**RaycastHit2D**
The cast results returned.

### Description

Casts a capsule against colliders in the PhysicsScene2D, returning the first intersection only.

A *CapsuleCast* is conceptually like dragging a capsule shape through the Scene in a particular direction. Any [Collider2D](Collider2D.md) making contact with the capsule can be detected and reported.  
  
This function returns a [RaycastHit2D](RaycastHit2D.md) object with a reference to the collider that is hit by the capsule (the collider property of the result will be NULL if nothing was hit) and contains both the point and normal of the contact where the capsule would touch the collider. It also returns the centroid where the capsule would be positioned for it to contact the collider at that point.  
  
The *layerMask* can be used to detect objects selectively only on certain layers (this allows you to apply the detection only to enemy characters, for example). Overloads of this method that use `contactFilter` can filter the results by the options available in [ContactFilter2D](ContactFilter2D.md).  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md), [RaycastHit2D](RaycastHit2D.md), [LayerMask](LayerMask.md), [Physics2D.DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md), [Physics2D.IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md), [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md).

---

## Declaration

```csharp
public int CapsuleCast(Vector2 origin,
Vector2 size,
CapsuleDirection2D capsuleDirection,
float angle,
Vector2 direction,
float distance,
RaycastHit2D[] results,
int layerMask = Physics2D.DefaultRaycastLayers);
```

## Declaration

```csharp
public int CapsuleCast(Vector2 origin,
Vector2 size,
CapsuleDirection2D capsuleDirection,
float angle,
Vector2 direction,
float distance,
ContactFilter2D contactFilter,
RaycastHit2D[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The point in 2D space where the capsule originates. |
| size | The size of the capsule. |
| capsuleDirection | The direction of the capsule. |
| angle | The angle of the capsule (in degrees). |
| direction | Vector representing the direction to cast the capsule. |
| distance | Maximum distance over which to cast the capsule. |
| results | The array to receive results. The size of the array determines the maximum number of results that can be returned. |
| layerMask | The filter used to detect Colliders only on certain layers. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

Casts a capsule against the Colliders in the PhysicsScene2D, returning all intersections.

A *CapsuleCast* is conceptually like dragging a capsule shape through the Scene in a particular direction. Any [Collider2D](Collider2D.md) making contact with the capsule can be detected and reported.  
  
This function returns an array of [RaycastHit2D](RaycastHit2D.md) object(s) with a reference to the collider that is hit by the capsule (the collider property of the result will be NULL if nothing was hit) and contains both the point and normal of the contact where the capsule would touch the collider. It also returns the centroid where the capsule would be positioned for it to contact the collider at that point.  
  
The integer return value is the number of objects that intersect the capsule (possibly zero) but the results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved. Note that you will always get zero results if you pass an empty array.  
  
The *layerMask* can be used to detect objects selectively only on certain layers (this allows you to apply the detection only to enemy characters, for example). Overloads of this method that use `contactFilter` can filter the results by the options available in [ContactFilter2D](ContactFilter2D.md).  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md), [RaycastHit2D](RaycastHit2D.md), [LayerMask](LayerMask.md), [Physics2D.DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md), [Physics2D.IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md), [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md).

---

## Declaration

```csharp
public int CapsuleCast(Vector2 origin,
Vector2 size,
CapsuleDirection2D capsuleDirection,
float angle,
Vector2 direction,
float distance,
ContactFilter2D contactFilter,
List<RaycastHit2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The point in 2D space where the capsule originates. |
| size | The size of the capsule. |
| capsuleDirection | The direction of the capsule. |
| angle | The angle of the capsule (in degrees). |
| direction | Vector representing the direction to cast the capsule. |
| distance | Maximum distance over which to cast the capsule. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth, or normal angle. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Casts a capsule against the Colliders in the PhysicsScene2D, returning all intersections.

A *CapsuleCast* is conceptually like dragging a capsule shape through the Scene in a particular direction. Any Collider making contact with the capsule can be detected and reported.  
  
The integer return value is the number of objects that intersect the capsule (possibly zero) but the results array will not be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
The results can also be filtered by the `contactFilter`.  
  
**NOTE:** All results are sorted into ascending distance order i.e. the first result is the closest.  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md) and [RaycastHit2D](RaycastHit2D.md).
