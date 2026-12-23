---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsLowLevelSettings2D-useFullLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsLowLevelSettings2D-useFullLayers.html"
source_sha256: 6a837204c35d11fdbf91e7fec1d29eba80cfd9ffcfeb9193349e825d6e7a67a0
---

# [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md).useFullLayers

## Declaration

```csharp
public bool useFullLayers;
```

### Description

Controls if full 64-bit layers are used based upon [PhysicsLowLevelSettings2D.physicsLayerNames](LowLevelPhysics2D.PhysicsLowLevelSettings2D-physicsLayerNames.md) or if not, the standard 32-bit layers based upon UnityEngine.LayerMask.
If a [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md) asset is assigned then the full layers ([PhysicsLowLevelSettings2D.physicsLayerNames](LowLevelPhysics2D.PhysicsLowLevelSettings2D-physicsLayerNames.md)) will be used if [PhysicsLowLevelSettings2D.useFullLayers](LowLevelPhysics2D.PhysicsLowLevelSettings2D-useFullLayers.md) is also active.
If no [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md) asset is assigned then the global layers (See UnityEngine.LayerMask) will be used.
