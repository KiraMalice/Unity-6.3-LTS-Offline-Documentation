---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverResult-collisionResults.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverResult-collisionResults.html"
source_sha256: 7c48d181a15d2782653f4818c13070dfd4bd04fc5b58198b7b9d6e9d5ddf65af
---

# [PhysicsQuery.WorldMoverResult](LowLevelPhysics2D.PhysicsQuery.WorldMoverResult.md).collisionResults

## Declaration

```csharp
public NativeArray<MoverCollision> collisionResults;
```

### Description

All the individual [MoverCollision](LowLevelPhysics2D.PhysicsShape.MoverCollision.md) results for all iterations.
Multiple non-unique contacts for the same [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) may be returned due to iterations, overlapping and casting.
This is only populated if [PhysicsQuery.WorldMoverInput.collisionResults](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-collisionResults.md) is true.
