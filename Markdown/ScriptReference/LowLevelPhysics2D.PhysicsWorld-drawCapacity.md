---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-drawCapacity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-drawCapacity.html"
source_sha256: cd308150463e42106f0a159049ceec7425029a246485135412892ec5b945c16f
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).drawCapacity

## Declaration

```csharp
public int drawCapacity;
```

### Description

Controls the draw capacity.
The draw capacity of the buffers when drawing are initially zero however increasing this value will mean buffers won't be resized when more elements are drawn and therefore no GC allocations will occur.
Changes won't take effect until exiting play mode. This value directly controls the capacity for each element type drawn.
This is only used in the Unity Editor or in a Development Player.
