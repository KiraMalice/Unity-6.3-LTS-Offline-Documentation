---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D.OverlapCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D.OverlapCapsule.html"
source_sha256: 1b15358547018fa101bc096dee937d4ba535a78fcb2b49e5c6ea8f19767e6b63
---

# [PhysicsScene2D](PhysicsScene2D.md).OverlapCapsule

## Declaration

```csharp
public Collider2D OverlapCapsule(Vector2 point,
Vector2 size,
CapsuleDirection2D direction,
float angle,
int layerMask = Physics2D.DefaultRaycastLayers);
```

## Declaration

```csharp
public Collider2D OverlapCapsule(Vector2 point,
Vector2 size,
CapsuleDirection2D direction,
float angle,
ContactFilter2D contactFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the capsule. |
| size | The size of the capsule. |
| direction | The direction of the capsule. |
| angle | The angle of the capsule. |
| layerMask | Filter to check objects only on specific layers. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask and Z depth. Note that the normal angle is not used for overlap testing. |

### Returns

**Collider2D**
The collider overlapping the capsule.

### Description

Checks a capsule against Colliders in the PhysicsScene2D, returning the first intersection only.

An "OverlapCapsule" is conceptually like looking at the Scene through a capsule shape to determine what can be seen. Any [Collider2D](Collider2D.md) seen can be detected and reported.  
  
This function returns a [Collider2D](Collider2D.md) that overlaps the capsule or NULL if nothing overlaps.  
  
The *layerMask* can be used to detect objects selectively only on certain layers (this allows you to apply the detection only to enemy characters, for example). Overloads of this method that use `contactFilter` can filter the results by the options available in [ContactFilter2D](ContactFilter2D.md).  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md), [LayerMask](LayerMask.md), [Physics2D.DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md), [Physics2D.IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md), [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md).

---

## Declaration

```csharp
public int OverlapCapsule(Vector2 point,
Vector2 size,
CapsuleDirection2D direction,
float angle,
Collider2D[] results,
int layerMask = Physics2D.DefaultRaycastLayers);
```

## Declaration

```csharp
public int OverlapCapsule(Vector2 point,
Vector2 size,
CapsuleDirection2D direction,
float angle,
ContactFilter2D contactFilter,
Collider2D[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the capsule. |
| size | The size of the capsule. |
| direction | The direction of the capsule. |
| angle | The angle of the capsule. |
| results | The array to receive results. The size of the array determines the maximum number of results that can be returned. |
| layerMask | Filter to check objects only on specific layers. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask and Z depth. Note that the normal angle is not used for overlap testing. |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

Checks a capsule against Colliders in the PhysicsScene2D, returning all intersections.

An "OverlapCapsule" is conceptually like looking at the Scene through a capsule shape to determine what can be seen. Any [Collider2D](Collider2D.md) seen can be detected and reported.  
  
This function returns an array of [Collider2D](Collider2D.md) that overlap the capsule.  
  
The integer return value is the number of objects that intersect the capsule (possibly zero) but the results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved. Note that you will always get zero results if you pass an empty array.  
  
The *layerMask* can be used to detect objects selectively only on certain layers (this allows you to apply the detection only to enemy characters, for example). Overloads of this method that use `contactFilter` can filter the results by the options available in [ContactFilter2D](ContactFilter2D.md).  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md), [LayerMask](LayerMask.md), [Physics2D.DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md), [Physics2D.IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md), [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md).

---

## Declaration

```csharp
public int OverlapCapsule(Vector2 point,
Vector2 size,
CapsuleDirection2D direction,
float angle,
ContactFilter2D contactFilter,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the capsule. |
| size | The size of the capsule. |
| direction | The direction of the capsule. |
| angle | The angle of the capsule. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask and Z depth. Note that the normal angle is not used for overlap testing. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Checks a capsule against Colliders in the PhysicsScene2D, returning all intersections.

An "OverlapCapsule" is conceptually like looking at the Scene through a capsule shape to determine what can be seen. Any [Collider2D](Collider2D.md) seen can be detected and reported.  
  
This function returns an array of [Collider2D](Collider2D.md) that overlap the capsule.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
The results can also be filtered by the `contactFilter`.
