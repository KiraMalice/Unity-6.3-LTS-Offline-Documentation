---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchImpulse.html"
source_sha256: b79b1d1a2967cafc9ab4044406ad6421284d705f032a9e3333a6cb4142d7447a
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).SetBatchImpulse

## Declaration

```csharp
public static void SetBatchImpulse(ReadOnlySpan<BatchImpulse> batch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| batch | The batch of bodies and values to set. |

### Description

Apply an impulse for a batch of [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) using a span of [BatchImpulse](LowLevelPhysics2D.PhysicsBody.BatchImpulse.md).
If invalid values are passed to the batch, they will simply be ignored.
For best performance, the bodies contained in the batch should all be part of the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).
If the bodies in the batch are not contained in the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md), the batch should be sorted by the [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) the bodies are contained within.
