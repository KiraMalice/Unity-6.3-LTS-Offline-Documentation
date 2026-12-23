---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConstantForce2D-relativeForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConstantForce2D-relativeForce.html"
source_sha256: dca7c44703ce37a36a1c87e879e22d89a9588e37e727cebc00d8c2dceccc8f9c
---

# [ConstantForce2D](ConstantForce2D.md).relativeForce

## Declaration

```csharp
public Vector2 relativeForce;
```

### Description

The linear force, relative to the rigid-body coordinate system, applied each physics update.

The `force` is specified in the local rigid-body coordinate frame i.e. dependent on the rigid-body rotation and is applied to the center-of-mass therefore no torque is generated.
