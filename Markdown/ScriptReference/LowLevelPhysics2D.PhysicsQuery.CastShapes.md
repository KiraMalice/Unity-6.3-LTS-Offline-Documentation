---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapes.html"
source_sha256: 349b600d1b130e29058d44a8ad4d5e779fb0d5afc55e8255e62f8e5f46c6cbd6
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).CastShapes

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsQuery.CastResult CastShapes(LowLevelPhysics2D.PhysicsQuery.CastShapePairInput castShapePairInput);
```

### Parameters

| Parameter | Description |
| --- | --- |
| castShapePairInput | The input describing the shape proxies and how they should move. |

### Returns

**CastResult**
The cast result.

### Description

Cast two shape proxies against each other.
Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required.
