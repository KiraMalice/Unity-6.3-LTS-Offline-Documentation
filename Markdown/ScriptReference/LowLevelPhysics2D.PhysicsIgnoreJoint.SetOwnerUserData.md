---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint.SetOwnerUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint.SetOwnerUserData.html"
source_sha256: 6e96f570fa8572ce8540842ab5f9a6eb900b3b4d08b73dc2904c9744ba585970
---

# [PhysicsIgnoreJoint](LowLevelPhysics2D.PhysicsIgnoreJoint.md).SetOwnerUserData

## Declaration

```csharp
public void SetOwnerUserData(LowLevelPhysics2D.PhysicsUserData physicsUserData,
int ownerKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsUserData | The user data to set. |
| ownerKey | Optional owner key returned when using [PhysicsJoint.SetOwner](LowLevelPhysics2D.PhysicsJoint.SetOwner.md). |

### Description

Set [PhysicsUserData](LowLevelPhysics2D.PhysicsUserData.md) that can be used for any purpose, typically by the owner only.
