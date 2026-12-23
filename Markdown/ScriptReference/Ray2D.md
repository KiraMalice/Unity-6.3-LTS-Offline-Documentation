---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Ray2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Ray2D.html"
source_sha256: e76c7051ce06659b2472410f88c044f9585524d48af63b5f0eb91e49d00ba9a6
---

# Ray2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A ray in 2D space.

A *ray* is a line segment that extends from a point in space in a specified direction. Rays have a number of uses in Unity but the most common is probably *raycasting*. This technique involves tracing along the path of a ray from its origin to determine if it intersects with any objects. This is useful for plotting the paths of projectiles, determining lines of sight and implementing many common game mechanics.  
  
Additional resources: [Physics2D.Raycast](Physics2D.Raycast.md), [Ray](Ray.md) class, [RaycastHit2D](RaycastHit2D.md) class.

### Properties

| Property | Description |
| --- | --- |
| [direction](Ray2D-direction.md) | The direction of the ray in world space. |
| [origin](Ray2D-origin.md) | The starting point of the ray in world space. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Ray2D](Ray2D-ctor.md) | Creates a 2D ray starting at origin along direction. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetPoint](Ray2D.GetPoint.md) | Get a point that lies a given distance along a ray. |
| [ToString](Ray2D.ToString.md) | Returns a formatted string for this 2D ray. |
