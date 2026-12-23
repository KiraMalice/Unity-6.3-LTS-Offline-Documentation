---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.Destroy.html"
source_sha256: 090d64cadd6c769455dcec07f71560ae1ee8dbd3df87dba363ea5c6845a7433e
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).Destroy

## Declaration

```csharp
public bool Destroy(bool updateBodyMass,
int ownerKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| updateBodyMass | Optional flag indicating if the body mass configuration should be updated. Not doing so is faster, especially when destroying multiple shapes. |
| ownerKey | Optional owner key returned when using [PhysicsShape.SetOwner](LowLevelPhysics2D.PhysicsShape.SetOwner.md). |

### Returns

**bool**
If the shape was destroyed or not.

### Description

Destroy the shape, destroying all [Contact](LowLevelPhysics2D.PhysicsShape.Contact.md) the shape is involved in.
If the object is owned with [PhysicsShape.SetOwner](LowLevelPhysics2D.PhysicsShape.SetOwner.md) then you must provide the owner key it returned. Failing to do so will return a warning and the shape will not be destroyed.
The lifetime of the specified owner object is not linked to this shape i.e. this shape will still be owned by the owner object, even if it is destroyed.
Shapes of type Chain cannot be destroyed here, they must be destroyed by their owning chain.
See [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md) and [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md).
