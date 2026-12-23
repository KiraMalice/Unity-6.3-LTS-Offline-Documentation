---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.GetSegmentIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.GetSegmentIndex.html"
source_sha256: 4ad7714451a2330cd0c376b4bd024e83ed12e784f882f54d009b0e8b2ce0955f
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).GetSegmentIndex

## Declaration

```csharp
public int GetSegmentIndex(LowLevelPhysics2D.PhysicsShape chainSegmentShape);
```

### Parameters

| Parameter | Description |
| --- | --- |
| chainSegmentShape | The chain segment shape to find the index of. |

### Returns

**int**
The index of the chain segment shape in its parent chain. This is a value of zero to the number of chain segment shapes - 1.

### Description

Get the index of the specified Chain Segment PhysicsShape.
