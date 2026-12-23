---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchVelocity.html"
source_sha256: 2a01382cc56f8868a3878081b8234516e4e718fdba35a2d2c91211afe3da281b
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).SetBatchVelocity

## Declaration

```csharp
public static void SetBatchVelocity(ReadOnlySpan<BatchVelocity> batch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| batch | The batch of bodies and values to set. |

### Description

Set the velocity for a batch of [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) using a span of [BatchVelocity](LowLevelPhysics2D.PhysicsBody.BatchVelocity.md).
If invalid values are passed to the batch, they will simply be ignored.
For best performance, the bodies contained in the batch should all be part of the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).
If the bodies in the batch are not contained in the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md), the batch should be sorted by the [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) the bodies are contained within.
