---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-isRenderingAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-isRenderingAllowed.html"
source_sha256: c7d793ef534eb461eaeb8e564280723591f832cc6965a1acf4cd33481f027e1a
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).isRenderingAllowed

## Declaration

```csharp
public static bool isRenderingAllowed;
```

### Description

Get if rendering is currently allowed.
Rendering is always allowed in the Editor however it is only allowed in build if [PhysicsLowLevelSettings2D.drawInBuild](LowLevelPhysics2D.PhysicsLowLevelSettings2D-drawInBuild.md) is active when building.
