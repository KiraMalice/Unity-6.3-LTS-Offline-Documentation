---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastResult.html"
source_sha256: 1ffa0d74a194c71f1dd268a0c73880f4e37123778db082a2757408e7fbb7fafd
---

# CastResult

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Cast result when performing ray-cast or shape-cast queries against geometry.

### Properties

| Property | Description |
| --- | --- |
| [fraction](LowLevelPhysics2D.PhysicsQuery.CastResult-fraction.md) | The fraction of the input translation at collision in the range (0 to 1). |
| [hit](LowLevelPhysics2D.PhysicsQuery.CastResult-hit.md) | Returns if the cast hit i.e. if the output is valid or not. |
| [iterations](LowLevelPhysics2D.PhysicsQuery.CastResult-iterations.md) | The number of iterations used in the calculation. |
| [normal](LowLevelPhysics2D.PhysicsQuery.CastResult-normal.md) | The surface normal at the point of contact. In all non-overlapped cases, this will be a unit-normal. If there was an initial overlap, the normal will be zero (degenerate) along with the CastResult.fraction being zero. |
| [point](LowLevelPhysics2D.PhysicsQuery.CastResult-point.md) | The point of contact. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](LowLevelPhysics2D.PhysicsQuery.CastResult-operator_CastResult.md) | Implicitly convert the cast output to a bool using the value in the CastResult.hit flag. |
