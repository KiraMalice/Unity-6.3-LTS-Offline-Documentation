---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsLowLevelSettings2D-bypassLowLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsLowLevelSettings2D-bypassLowLevel.html"
source_sha256: 0c23d618aa5f06bfbc9c50adb01964f5f8f07e82a05e6978dbc7d8baf5c06453
---

# [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md).bypassLowLevel

## Declaration

```csharp
public bool bypassLowLevel;
```

### Description

Controls the simulation and rendering of any [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).
When true, no automatic simulation or rendering will occur (bypassed).
When false, normal operation occurs with automatic simulation and rendering.
The only case for this to be true is when the low-level physics is not being used at all so this would remove any overhead of simulation or rendering but in most cases, this should be false which is the default.
