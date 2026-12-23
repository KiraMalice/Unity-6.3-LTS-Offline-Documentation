---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColliderDistance2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColliderDistance2D.html"
source_sha256: 6ccd2a017b0e2a1f588cc6f49404836e73bfa2718fef021fd7b5eaf4995bb15e
---

# ColliderDistance2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Represents the separation or overlap of two [Collider2D](Collider2D.md).

The [ColliderDistance2D](ColliderDistance2D.md) primarily defines a point on the exterior of each [Collider2D](Collider2D.md) along with the [distance](ColliderDistance2D-distance.md) between those two points. The [distance](ColliderDistance2D-distance.md) between them can be positive indicating that the [Collider2D](Collider2D.md) are separated (not overlapped), zero indicating that they are touching (but not overlapped) or negative indicating that they are overlapped.  
  
A [normal](ColliderDistance2D-normal.md) is provided that is a normalized vector that points from [pointB](ColliderDistance2D-pointB.md) to [pointA](ColliderDistance2D-pointA.md). This vector, when scaled with the [distance](ColliderDistance2D-distance.md), provide a vector that can be used to move the [Collider2D](Collider2D.md) so that they are no longer overlapped (if the [distance](ColliderDistance2D-distance.md) is negative) or so they are touching (if the [distance](ColliderDistance2D-distance.md) is positive).  
  
A common use-case for this is solving overlaps between two [Collider2D](Collider2D.md), particularly when attached to a [Rigidbody2D](Rigidbody2D.md) set to be [RigidbodyType2D.Kinematic](RigidbodyType2D.Kinematic.md).  
  
Additional resources: [Physics2D.Distance](Physics2D.Distance.md), [Collider2D.Distance](Collider2D.Distance.md) and [Rigidbody2D.Distance](Rigidbody2D.Distance.md).

### Properties

| Property | Description |
| --- | --- |
| [distance](ColliderDistance2D-distance.md) | Gets the distance between two colliders. |
| [isOverlapped](ColliderDistance2D-isOverlapped.md) | Gets whether the distance represents an overlap or not. |
| [isValid](ColliderDistance2D-isValid.md) | Gets whether the distance is valid or not. |
| [normal](ColliderDistance2D-normal.md) | A normalized vector that points from pointB to pointA. |
| [pointA](ColliderDistance2D-pointA.md) | A point on a Collider2D that is a specific distance away from pointB. |
| [pointB](ColliderDistance2D-pointB.md) | A point on a Collider2D that is a specific distance away from pointA. |
