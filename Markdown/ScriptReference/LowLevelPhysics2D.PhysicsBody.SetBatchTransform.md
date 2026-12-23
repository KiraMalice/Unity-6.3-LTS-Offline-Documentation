---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchTransform.html"
source_sha256: 54d1bf3941b8f58f072cc6091abcdf3fd392883e35bf5fbd5bcfed4a013b6992
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).SetBatchTransform

## Declaration

```csharp
public static void SetBatchTransform(ReadOnlySpan<BatchTransform> batch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| batch | The batch of bodies and values to set. |

### Description

Set the transform for a batch of [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) using a span of [BatchTransform](LowLevelPhysics2D.PhysicsBody.BatchTransform.md).
If invalid values are passed to the batch, they will simply be ignored.
For best performance, the bodies contained in the batch should all be part of the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).
If the bodies in the batch are not contained in the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md), the batch should be sorted by the [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) the bodies are contained within.
