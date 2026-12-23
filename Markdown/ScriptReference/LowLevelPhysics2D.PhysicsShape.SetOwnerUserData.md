---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.SetOwnerUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.SetOwnerUserData.html"
source_sha256: a601ad727215aa657d311ba6a8c1cad7ba8c772d730134406bfbbc28c92d8298
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).SetOwnerUserData

## Declaration

```csharp
public void SetOwnerUserData(LowLevelPhysics2D.PhysicsUserData physicsUserData,
int ownerKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsUserData | The user data to set. |
| ownerKey | Optional owner key returned when using [PhysicsShape.SetOwner](LowLevelPhysics2D.PhysicsShape.SetOwner.md). |

### Description

Set [PhysicsUserData](LowLevelPhysics2D.PhysicsUserData.md) that can be used for any purpose, typically by the owner only.
