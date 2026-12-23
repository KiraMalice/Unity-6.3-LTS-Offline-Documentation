---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDestructor.SliceResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDestructor.SliceResult.html"
source_sha256: d7f15b9c09c7fedb0ab74c30888a19eb75bf29e574b069b39069f0521d4ce054
---

# SliceResult

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The result of a slice operation. This must be disposed of after use otherwise leaks will occur.
See [PhysicsDestructor.Slice](LowLevelPhysics2D.PhysicsDestructor.Slice.md).

### Properties

| Property | Description |
| --- | --- |
| [leftGeometry](LowLevelPhysics2D.PhysicsDestructor.SliceResult-leftGeometry.md) | The geometry that was sliced on the "left" of the line. |
| [rightGeometry](LowLevelPhysics2D.PhysicsDestructor.SliceResult-rightGeometry.md) | The geometry that was sliced on the "right" of the line. |
| [transform](LowLevelPhysics2D.PhysicsDestructor.SliceResult-transform.md) | The transform used when slicing. All returned geometry uses this. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](LowLevelPhysics2D.PhysicsDestructor.SliceResult.Dispose.md) | Dispose of the slice result. |
