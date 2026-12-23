---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-customColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-customColor.html"
source_sha256: 50ede9906cda192586ceeaa7834ae86c7e5132b8a2cca2cbcece86037c7ee1a5
---

# [PhysicsShape.SurfaceMaterial](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.md).customColor

## Declaration

```csharp
public Color32 customColor;
```

### Description

Custom debug draw color. Any color value other than (0,0,0,0) will be used to render the shape.
This value is passed back when using the PhysicsWorld debug drawing. The alpha value here is always ignored.
This is only used in the Unity Editor or in a Development Player.
See UnityEngine.Color.clear and LowLevelPhysics2D.PhysicsWorld.Draw.
