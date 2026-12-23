---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-hugeWorldExtent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-hugeWorldExtent.html"
source_sha256: 526862416520dd62e920194ecc50068ae57691b6a4b21a2ece39595387d59c4a
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).hugeWorldExtent

## Declaration

```csharp
public static float hugeWorldExtent;
```

### Description

Positions greater than about 16km will have precision problems, so 100km as a limit should be fine in all cases. This is used to detect bad values.
This value is 100000.0f \* [PhysicsWorld.lengthUnitsPerMeter](LowLevelPhysics2D.PhysicsWorld-lengthUnitsPerMeter.md).
