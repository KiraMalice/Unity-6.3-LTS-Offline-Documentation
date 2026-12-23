---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D.OverlapPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D.OverlapPoint.html"
source_sha256: c9c20eace427aadcbd78da8750622b59eb0ccd7f980f7c519273f5d53a9b688e
---

# [PhysicsScene2D](PhysicsScene2D.md).OverlapPoint

## Declaration

```csharp
public Collider2D OverlapPoint(Vector2 point,
int layerMask = Physics2D.DefaultRaycastLayers);
```

## Declaration

```csharp
public Collider2D OverlapPoint(Vector2 point,
ContactFilter2D contactFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | A point in world space. |
| layerMask | Filter to check objects only on specific layers. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask and Z depth. Note that the normal angle is not used for overlap testing. |

### Returns

**Collider2D**
The collider overlapping the point.

### Description

Checks a point against Colliders in the PhysicsScene2D, returning the first intersection only.

An "OverlapPoint" is conceptually like looking at the Scene through an infinitely small hole to determine what can be seen. Any [Collider2D](Collider2D.md) seen can be detected and reported.  
  
This function returns a [Collider2D](Collider2D.md) that overlaps the point or NULL if nothing overlaps.  
  
The *layerMask* can be used to detect objects selectively only on certain layers (this allows you to apply the detection only to enemy characters, for example). Overloads of this method that use `contactFilter` can filter the results by the options available in [ContactFilter2D](ContactFilter2D.md).  
  
This function will never detect an [EdgeCollider2D](EdgeCollider2D.md) as a point cannot ever perfectly overlap the infinitely thin edge defined by that collider.  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md), [LayerMask](LayerMask.md), [Physics2D.DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md), [Physics2D.IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md), [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md), [Collider2D.OverlapPoint](Collider2D.OverlapPoint.md) & [Rigidbody2D.OverlapPoint](Rigidbody2D.OverlapPoint.md).

---

## Declaration

```csharp
public int OverlapPoint(Vector2 point,
Collider2D[] results,
int layerMask = Physics2D.DefaultRaycastLayers);
```

## Declaration

```csharp
public int OverlapPoint(Vector2 point,
ContactFilter2D contactFilter,
Collider2D[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | A point in world space. |
| results | The array to receive results. The size of the array determines the maximum number of results that can be returned. |
| layerMask | Filter to check objects only on specific layers. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask and Z depth. Note that the normal angle is not used for overlap testing. |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

Checks a point against Colliders in the PhysicsScene2D, returning all intersections.

An "OverlapPoint" is conceptually like looking at the Scene through an infinitely small hole to determine what can be seen. Any [Collider2D](Collider2D.md) seen can be detected and reported.  
  
This function returns an array of [Collider2D](Collider2D.md) that overlap the point.  
  
The integer return value is the number of objects that intersect the point (possibly zero) but the results array will not be resized if it doesn't contain enough elements to report all the results. The significance of this is that no memory is allocated for the results and so garbage collection performance is improved. Note that you will always get zero results if you pass an empty array.  
  
The *layerMask* can be used to detect objects selectively only on certain layers (this allows you to apply the detection only to enemy characters, for example). Overloads of this method that use `contactFilter` can filter the results by the options available in [ContactFilter2D](ContactFilter2D.md).  
  
This function will never detect an [EdgeCollider2D](EdgeCollider2D.md) as a point cannot ever perfectly overlap the infinitely thin edge defined by that collider.  
  
Additional resources: [PhysicsScene2D](PhysicsScene2D.md), [LayerMask](LayerMask.md), [Physics2D.DefaultRaycastLayers](Physics2D.DefaultRaycastLayers.md), [Physics2D.IgnoreRaycastLayer](Physics2D.IgnoreRaycastLayer.md), [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md), [Collider2D.OverlapPoint](Collider2D.OverlapPoint.md) & [Rigidbody2D.OverlapPoint](Rigidbody2D.OverlapPoint.md).

---

## Declaration

```csharp
public int OverlapPoint(Vector2 point,
ContactFilter2D contactFilter,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | A point in world space. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask and Z depth. Note that the normal angle is not used for overlap testing. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Checks a point against Colliders in the PhysicsScene2D, returning all intersections.

An "OverlapPoint" is conceptually like looking at the Scene through an infinitely small hole to determine what can be seen. Any [Collider2D](Collider2D.md) seen can be detected and reported.  
  
This function returns an array of [Collider2D](Collider2D.md) that overlap the point.  
  
The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.  
  
The results can also be filtered by the `contactFilter`.
