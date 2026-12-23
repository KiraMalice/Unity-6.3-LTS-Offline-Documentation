---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-useFullLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-useFullLayers.html"
source_sha256: 47312f41e4fe6486ad1bbb29c9b92c89edd7fae590eacd8fb57299162a3b5805
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).useFullLayers

## Declaration

```csharp
public static bool useFullLayers;
```

### Description

Indicates if the option of [PhysicsLowLevelSettings2D.useFullLayers](LowLevelPhysics2D.PhysicsLowLevelSettings2D-useFullLayers.md) is active or not.
If no [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md) asset is assigned, this option will return false (inactive).
When active, the 64-bit layers are used (see [PhysicsLowLevelSettings2D.physicsLayerNames](LowLevelPhysics2D.PhysicsLowLevelSettings2D-physicsLayerNames.md)) for property drawers and [PhysicsLayers.GetLayerMask](LowLevelPhysics2D.PhysicsLayers.GetLayerMask.md).
When inactive, the 32-bit layers are used (see UnityEngine.LayerMask) for property drawers and [PhysicsLayers.GetLayerMask](LowLevelPhysics2D.PhysicsLayers.GetLayerMask.md).
In all cases, the physics system itself will always use the full 64-bit layers assigned, however when using 32-bit layers, the top 32-bits will be set to zero.
