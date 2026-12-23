---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-contactFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-contactFilter.html"
source_sha256: eee28638c8ec645c945e5fa62a0e25c574b6ad5a4796768ab90513a84ede385a
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).contactFilter

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactFilter contactFilter;
```

### Description

The contact filter used to control which contacts this shape can participate in.

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes usability issues as a property.
