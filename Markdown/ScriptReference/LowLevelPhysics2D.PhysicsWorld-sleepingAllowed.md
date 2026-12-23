---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-sleepingAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-sleepingAllowed.html"
source_sha256: 7bf9324006e1c9021928570c470331caf3591b06f0b0d7c37344c48858bfb67b
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).sleepingAllowed

## Declaration

```csharp
public bool sleepingAllowed;
```

### Description

Controls if bodies go to sleep when not moving and not interacting.
Sleeping can provide a significant performance improvement when many Dynamic or Kinematic bodies are in the world.
