---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-bypassLowLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-bypassLowLevel.html"
source_sha256: c25a49d6dc20bca9b4ab69e82375b143b5f7fb1d99cd3bfba89e6c34e9de41c4
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).bypassLowLevel

## Declaration

```csharp
public static bool bypassLowLevel;
```

### Description

Get if the low-level physics is currently bypassed or not.
When bypassed, no simulations or rendering will occur reducing it to near-zero CPU overhead.
This can be controlled via [PhysicsLowLevelSettings2D.bypassLowLevel](LowLevelPhysics2D.PhysicsLowLevelSettings2D-bypassLowLevel.md).
