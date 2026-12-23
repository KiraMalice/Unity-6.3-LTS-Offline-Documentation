---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.SphereCastAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.SphereCastAll.html"
source_sha256: 1445bb543ca14a63eb7ac43e0a1a15b59dc193746dde8c437b7a61bc89dbc0fb
---

# [Physics](Physics.md).SphereCastAll

## Declaration

```csharp
public static RaycastHit[] SphereCastAll(Vector3 origin,
float radius,
Vector3 direction,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The center of the sphere at the start of the sweep. |
| radius | The radius of the sphere. |
| direction | The direction in which to sweep the sphere. |
| maxDistance | The max length of the sweep. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a sphere. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**RaycastHit[]**
An array of all colliders hit in the sweep.

### Description

Like [Physics.SphereCast](Physics.SphereCast.md), but this function will return all hits the sphere sweep intersects.

Casts a sphere against all colliders in the Scene and returns detailed information on each collider which was hit.
This is useful when a Raycast does not give enough precision, because you want to find out if an object of a specific size,
such as a character, will be able to move somewhere without colliding with anything on the way.  
  
**Notes:** For colliders that overlap the sphere at the start of the sweep, [RaycastHit.normal](RaycastHit-normal.md) is set opposite to the direction of the sweep, [RaycastHit.distance](RaycastHit-distance.md) is set to zero, and the zero vector gets returned in [RaycastHit.point](RaycastHit-point.md). You might want to check whether this is the case in your particular query and perform additional queries to refine the result. Passing a zero radius results in undefined output and doesn't always behave the same as [Physics.Raycast](Physics.Raycast.md).  
  
Additional resources: [Physics.SphereCast](Physics.SphereCast.md), [Physics.CapsuleCast](Physics.CapsuleCast.md), [Physics.Raycast](Physics.Raycast.md), [Rigidbody.SweepTest](Rigidbody.SweepTest.md).

---

## Declaration

```csharp
public static RaycastHit[] SphereCastAll(Ray ray,
float radius,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The starting point and direction of the ray into which the sphere sweep is cast. |
| radius | The radius of the sphere. |
| maxDistance | The max length of the sweep. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a sphere. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Description

Like [Physics.SphereCast](Physics.SphereCast.md), but this function will return all hits the sphere sweep intersects.
