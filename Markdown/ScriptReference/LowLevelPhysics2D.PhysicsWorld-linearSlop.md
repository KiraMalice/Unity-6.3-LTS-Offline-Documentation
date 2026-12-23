---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-linearSlop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-linearSlop.html"
source_sha256: 0f4708de3e6c55eacc2e262fc49465da1f7b5976ac2df622441e9ea2c8859ca7
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).linearSlop

## Declaration

```csharp
public static float linearSlop;
```

### Description

A small length used as a collision and constraint tolerance, in meters. Usually it is chosen to be numerically significant, but visually insignificant.
This value is 0.005f \* [PhysicsWorld.lengthUnitsPerMeter](LowLevelPhysics2D.PhysicsWorld-lengthUnitsPerMeter.md). Normally this is 0.5cm.
