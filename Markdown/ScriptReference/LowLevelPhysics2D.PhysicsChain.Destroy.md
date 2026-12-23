---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.Destroy.html"
source_sha256: 2bc26bddffc4dfa76f84306078e7bbdee3b993a8d1bff322136877ddf58b7523
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).Destroy

## Declaration

```csharp
public bool Destroy(int ownerKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ownerKey | Optional owner key returned when using [PhysicsChain.SetOwner](LowLevelPhysics2D.PhysicsChain.SetOwner.md). |

### Returns

**bool**
If the chain was destroyed or not.

### Description

Destroy the [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md) and all the [PhysicsShape.ShapeType.ChainSegment](LowLevelPhysics2D.PhysicsShape.ShapeType.ChainSegment.md) it owns.
If the object is owned with [PhysicsChain.SetOwner](LowLevelPhysics2D.PhysicsChain.SetOwner.md) then you must provide the owner key it returned. Failing to do so will return a warning and the chain will not be destroyed.
The lifetime of the specified owner object is not linked to this chain i.e. this chain will still be owned by the owner object, even if it is destroyed.
This is the only way to destroy shapes of type [PhysicsShape.ShapeType.ChainSegment](LowLevelPhysics2D.PhysicsShape.ShapeType.ChainSegment.md) if they were created by a [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).
