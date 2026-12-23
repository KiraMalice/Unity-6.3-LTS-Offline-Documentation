---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastRayInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastRayInput.html"
source_sha256: 994f24fbc7f694e7e3ec4f9bc04fc62dd555cf3f067b438049006d871ed31a9d
---

# CastRayInput

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Cast-Ray arguments used by CastRay queries.

### Properties

| Property | Description |
| --- | --- |
| [maxFraction](LowLevelPhysics2D.PhysicsQuery.CastRayInput-maxFraction.md) | The maximum fraction of the translation to consider in the range (0 to 1), typically 1. |
| [origin](LowLevelPhysics2D.PhysicsQuery.CastRayInput-origin.md) | The origin (start) of the ray. |
| [translation](LowLevelPhysics2D.PhysicsQuery.CastRayInput-translation.md) | The translation relative to the CastRayInput.origin of the ray. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsQuery.CastRayInput](LowLevelPhysics2D.PhysicsQuery.CastRayInput-ctor.md) | Create a default Cast Ray input. |

### Static Methods

| Method | Description |
| --- | --- |
| [FromTo](LowLevelPhysics2D.PhysicsQuery.CastRayInput.FromTo.md) | Calculate a Cast-Ray given two positions. |
