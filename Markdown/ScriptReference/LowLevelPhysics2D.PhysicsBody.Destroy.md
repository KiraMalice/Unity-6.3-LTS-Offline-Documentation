---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.Destroy.html"
source_sha256: 0a05eb479e258e397913cf2f8b9ffd5e11b469c0260255d8c4581d0ad5d44aed
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).Destroy

## Declaration

```csharp
public bool Destroy(int ownerKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ownerKey | Optional owner key returned when using [PhysicsBody.SetOwner](LowLevelPhysics2D.PhysicsBody.SetOwner.md). |

### Returns

**bool**
If the body was destroyed or not.

### Description

Destroy a body, destroying all attached [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) and [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md).
If the object is owned with [PhysicsBody.SetOwner](LowLevelPhysics2D.PhysicsBody.SetOwner.md) then you must provide the owner key it returned. Failing to do so will return a warning and the body will not be destroyed.
