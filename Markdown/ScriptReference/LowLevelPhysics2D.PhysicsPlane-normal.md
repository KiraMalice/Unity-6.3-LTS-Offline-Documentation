---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsPlane-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsPlane-normal.html"
source_sha256: d37f599ffd7e517ff6685eea753aa80abfd688e9abe0ed5df9541bf381a2abcd
---

# [PhysicsPlane](LowLevelPhysics2D.PhysicsPlane.md).normal

## Declaration

```csharp
public Vector2 normal;
```

### Description

The plane normal. This must be normalized for the plane to be valid.

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes usability issues as a property.
