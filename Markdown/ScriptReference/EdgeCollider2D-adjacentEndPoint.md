---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EdgeCollider2D-adjacentEndPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EdgeCollider2D-adjacentEndPoint.html"
source_sha256: b6f206cd93a58b618931acb557b05d1ed1f024b700e15e470666e72cc5345e5b
---

# [EdgeCollider2D](EdgeCollider2D.md).adjacentEndPoint

## Declaration

```csharp
public Vector2 adjacentEndPoint;
```

### Description

Defines the position of a virtual point adjacent to the end point of the EdgeCollider2D.

An EdgeCollider2D is made up of contiguous edges defined by a set of points adjacent to each other. When a collision occurs with a point along the Collider, Unity uses the two edges the point makes with its adjacent points to form a collision normal, and calculate the collision response. This produces a continuous edge chain and an uninterrupted collision surface.  
  
However, when a collision occurs with the start or end point of the Edge Collider, Unity is unable to form a collision normal with a single edge and so the collision normal becomes the direction of motion of the collision.  
  
This property defines a virtual point that is adjacent to the end point to create a "virtual edge" from which Unity calculates and forms a collision normal. This point is only used when [useAdjacentEndPoint](EdgeCollider2D-useAdjacentEndPoint.md) it set to true. The "virtual edge” formed cannot be collided with and only a collision normal is used  
  
An important and useful use case for this feature is to allow multiple [EdgeCollider2D](EdgeCollider2D.md)s to connect together by specifying [adjacentStartPoint](EdgeCollider2D-adjacentStartPoint.md) and [adjacentEndPoint](EdgeCollider2D-adjacentEndPoint.md) that overlap the points of other [EdgeCollider2D](EdgeCollider2D.md)s. This produces a seamless transition for collisions when moving across multiple [EdgeCollider2D](EdgeCollider2D.md)s.
