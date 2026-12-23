---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-maxIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-maxIterations.html"
source_sha256: 1604baa5b9be342db39ca59ef23fdf7754f7a0ce14e398f0dd58a116057fd677
---

# [PhysicsQuery.WorldMoverInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.md).maxIterations

## Declaration

```csharp
public int maxIterations;
```

### Description

Solving a movement is iterative and will continue until the maximum allowed iterations has been achieve, controlled by this value.
The maximum allowed iterations will not always be used and solving will cease if the iteration movement falls below the square of the [PhysicsQuery.WorldMoverInput.moveTolerance](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-moveTolerance.md).
