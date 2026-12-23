---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsJoint.SetOwnerUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsJoint.SetOwnerUserData.html"
source_sha256: 5d61aed2916415993b6230bb8b5c441f1582145a9563e2835799b88d4066a5f2
---

# [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md).SetOwnerUserData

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
