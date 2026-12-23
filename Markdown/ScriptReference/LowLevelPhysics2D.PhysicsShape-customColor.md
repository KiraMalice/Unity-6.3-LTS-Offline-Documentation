---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-customColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-customColor.html"
source_sha256: a9471d9b485253317645464520e5d1630ebe2100312656694a6d8614df6883a4
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).customColor

## Declaration

```csharp
public Color32 customColor;
```

### Description

Custom debug draw color. Any color value other than UnityEngine.Color.clear (RGBA=0) will be used to render the shape..
This value is passed back when using the PhysicsWorld debug drawing. The alpha value here is always ignored.
This is only used in the Unity Editor or in a Development Player.
This is assigned to the current [PhysicsShape.surfaceMaterial](LowLevelPhysics2D.PhysicsShape-surfaceMaterial.md).
See LowLevelPhysics2D.PhysicsWorld.Draw.
