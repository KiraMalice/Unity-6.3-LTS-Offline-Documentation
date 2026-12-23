---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRotate-direction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRotate-direction.html"
source_sha256: 4ce6c8d59629646f2bb189b80a1bf9f792b30969e3234ad4bb7ba0bcbc769625
---

# [PhysicsRotate](LowLevelPhysics2D.PhysicsRotate.md).direction

## Declaration

```csharp
public Vector2 direction;
```

### Description

The rotation direction where X = cos(angle) and Y = sin(angle).
This should always be normalized otherwise warnings will be produced when used, however this is not enforced.
See [PhysicsRotate.isNormalized](LowLevelPhysics2D.PhysicsRotate-isNormalized.md) and [PhysicsRotate.Normalized](LowLevelPhysics2D.PhysicsRotate.Normalized.md).

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes usability issues as a property.
