---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit2D.html"
source_sha256: e0a707cd98040fb00c4d53a2cfb57255d08790e6cca1e24cbd77a99da942e0f6
---

# RaycastHit2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Returns information about 2D Colliders detected by a 2D physics query in the scene.

The RaycastHit2D struct is used to return results from many 2D physics queries. It contains many pieces of information about a detection result including the [Collider2D](Collider2D.md) detected along with extra detail such as the contact point, the distance traversed to that contact point, the contact normal at that contact point etc.  
  
When using any physics query that returns a RaycastHit2D, you should always first check to see if it contains a valid result which indicates that a hit (intersection) was detected. You can do this by checking if the RaycastHit2D is `true` or `false` (see code examples). Also, when the result is invalid, all the RaycastHit2D fields will be at their default.  
  
**NOTE**: This type is also used by the following physics queries:  
  
Additional resources: [Physics2D.Raycast](Physics2D.Raycast.md), [Physics2D.Linecast](Physics2D.Linecast.md), [Physics2D.BoxCast](Physics2D.BoxCast.md), [Physics2D.CapsuleCast](Physics2D.CapsuleCast.md), [Physics2D.CircleCast](Physics2D.CircleCast.md), [Physics2D.GetRayIntersection](Physics2D.GetRayIntersection.md), [Collider2D.Cast](Collider2D.Cast.md), [Rigidbody2D.Cast](Rigidbody2D.Cast.md), [PhysicsScene2D.Raycast](PhysicsScene2D.Raycast.md), [PhysicsScene2D.Linecast](PhysicsScene2D.Linecast.md), [PhysicsScene2D.BoxCast](PhysicsScene2D.BoxCast.md), [PhysicsScene2D.CapsuleCast](PhysicsScene2D.CapsuleCast.md), [PhysicsScene2D.CircleCast](PhysicsScene2D.CircleCast.md) and [PhysicsScene2D.GetRayIntersection](PhysicsScene2D.GetRayIntersection.md).

### Properties

| Property | Description |
| --- | --- |
| [centroid](RaycastHit2D-centroid.md) | The world space centroid (center) of the physics query shape when it intersects. |
| [collider](RaycastHit2D-collider.md) | The Collider2D detected by the physics query. |
| [distance](RaycastHit2D-distance.md) | The distance the physics query traversed before it detected a Collider2D. |
| [fraction](RaycastHit2D-fraction.md) | The fraction of the distance specified to the physics query before it detected a Collider2D. |
| [normal](RaycastHit2D-normal.md) | The surface normal of the detected Collider2D. |
| [point](RaycastHit2D-point.md) | The world space position where the physics query shape intersected with the detected Collider2D surface. |
| [rigidbody](RaycastHit2D-rigidbody.md) | The Rigidbody2D that the Collider2D detected by the physics query is attached to. |
| [transform](RaycastHit2D-transform.md) | The Transform on the GameObject that the Collider2D is attached to. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](RaycastHit2D-operator_RaycastHit2D.md) | Implicit operator used to return a true or false result indicating if the result is valid or not. |
