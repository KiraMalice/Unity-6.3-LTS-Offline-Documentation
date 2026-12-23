---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsPlane-offset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsPlane-offset.html"
source_sha256: d503c4512cac6d0c6b070729eca3b8b57f6be23896d0f12f57209e17a764a561
---

# [PhysicsPlane](LowLevelPhysics2D.PhysicsPlane.md).offset

## Declaration

```csharp
public float offset;
```

### Description

The signed distance from the world origin to the plane, measured along [PhysicsPlane.normal](LowLevelPhysics2D.PhysicsPlane-normal.md).
A point lies on the plane when its dot product with the normal equals this offset.

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes usability issues as a property.
