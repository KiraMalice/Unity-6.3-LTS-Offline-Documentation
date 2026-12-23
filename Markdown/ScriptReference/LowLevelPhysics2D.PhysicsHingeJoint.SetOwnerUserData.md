---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint.SetOwnerUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint.SetOwnerUserData.html"
source_sha256: b667795f7cf5990f50366a91ee350cafd1b6a5738fefcbf7702aa55adb9428e4
---

# [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint.md).SetOwnerUserData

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
