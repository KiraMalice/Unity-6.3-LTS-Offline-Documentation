---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-moveTolerance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-moveTolerance.html"
source_sha256: dc8263745ee68606f73a5fd7af8a94df3c7de64be14a016fe6e537b16eb51c22
---

# [PhysicsQuery.WorldMoverInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.md).moveTolerance

## Declaration

```csharp
public float moveTolerance;
```

### Description

Solving a movement will cease if the movement falls below the square of this value.
By default, this value is extremely small.
Too high a value will result in solving ceasing too quickly, too small will result in all allowed [PhysicsQuery.WorldMoverInput.maxIterations](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-maxIterations.md) being used.
