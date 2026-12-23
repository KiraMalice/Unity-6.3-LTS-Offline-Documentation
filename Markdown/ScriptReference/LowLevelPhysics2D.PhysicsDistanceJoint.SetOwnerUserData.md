---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.SetOwnerUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.SetOwnerUserData.html"
source_sha256: 05f0761bba3eef584b1ddb68de1a7307f54c7f3341c6ea74cf7809786f83280f
---

# [PhysicsDistanceJoint](LowLevelPhysics2D.PhysicsDistanceJoint.md).SetOwnerUserData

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
