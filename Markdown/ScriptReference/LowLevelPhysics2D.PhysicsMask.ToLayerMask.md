---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMask.ToLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMask.ToLayerMask.html"
source_sha256: 3c7ae132f1560c64eb51d6289561c2ea2feb8341ffb374d40e2d3e5240c39551
---

# [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md).ToLayerMask

## Declaration

```csharp
public LayerMask ToLayerMask();
```

### Returns

**LayerMask**
A 32-bit layer-mask converted from the lower 32-bits of the 64-bit mask.

### Description

Convert the lower 32-bits of the 64-bit mask to the 32-bit UnityEngine.LayerMask.
A UnityEngine.LayerMask is only 32-bits wide so the upper 32-bits of the PhysicsMask will be ignored.
