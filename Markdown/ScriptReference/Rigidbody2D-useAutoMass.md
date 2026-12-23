---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-useAutoMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-useAutoMass.html"
source_sha256: 75e6f4d04a5e4b5546d15a854cfeec165f03d6a008bef5e731f721aa22bb5964
---

# [Rigidbody2D](Rigidbody2D.md).useAutoMass

## Declaration

```csharp
public bool useAutoMass;
```

### Description

Should the total rigid-body [mass](Rigidbody2D-mass.md) be automatically calculated from the [Collider2D.density](Collider2D-density.md) of attached colliders?

When false, the explicitly set [mass](Rigidbody2D-mass.md) is used for the rigid-body mass. When true, the mass is automatically calculated from all attached [Collider2D](Collider2D.md) as a product of their [Collider2D.density](Collider2D-density.md) and area.  
  
When true, inside the Unity editor, the [Collider2D.density](Collider2D-density.md) property will appear on any attached [Collider2D](Collider2D.md) and the [mass](Rigidbody2D-mass.md) property will become read-only.  
  
When false, the [mass](Rigidbody2D-mass.md) property can be written to and the [Collider2D.density](Collider2D-density.md) property is not shown.  
  
Additional resources: [mass](Rigidbody2D-mass.md), [Collider2D.density](Collider2D-density.md).
