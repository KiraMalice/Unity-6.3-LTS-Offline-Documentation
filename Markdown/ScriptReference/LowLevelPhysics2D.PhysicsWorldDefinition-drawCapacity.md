---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-drawCapacity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-drawCapacity.html"
source_sha256: eed5d0c69092898d5885e2f221250b82ffd7378f6e3dbe1b6f9ea70c87427894
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).drawCapacity

## Declaration

```csharp
public int drawCapacity;
```

### Description

Controls the draw capacity.
The draw capacity of the buffers when drawing are initially zero however increasing this value will mean buffers won't be resized when more elements are drawn and therefore no GC allocations will occur.
Changes won't take effect until exiting play mode. This value directly controls the capacity for each element type drawn.
This is only used in the Unity Editor or in a Development Player.
See [PhysicsWorld.drawCapacity](LowLevelPhysics2D.PhysicsWorld-drawCapacity.md).
