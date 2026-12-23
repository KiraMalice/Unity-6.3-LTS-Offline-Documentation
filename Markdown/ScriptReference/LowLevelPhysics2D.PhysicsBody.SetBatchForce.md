---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.SetBatchForce.html"
source_sha256: e683f5cc9532033f13aa9cc82fdcf868d4d806b9c85abb8541c18725688fe409
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).SetBatchForce

## Declaration

```csharp
public static void SetBatchForce(ReadOnlySpan<BatchForce> batch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| batch | The batch of bodies and values to set. |

### Description

Apply a force for a batch of [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) using a span of [BatchForce](LowLevelPhysics2D.PhysicsBody.BatchForce.md).
If invalid values are passed to the batch, they will simply be ignored.
For best performance, the bodies contained in the batch should all be part of the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).
If the bodies in the batch are not contained in the same [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md), the batch should be sorted by the [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) the bodies are contained within.
