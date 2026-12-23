---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-sideFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-sideFriction.html"
source_sha256: d3a26d80033f8da0fcd17ba684de0e4202bf0b2d84fc9c93d48e69444bbe8bcf
---

**Removed**

# [PlatformEffector2D](PlatformEffector2D.md).sideFriction

## Declaration

```csharp
Obsolete 

public bool sideFriction;
```

### Description

Whether friction should be used on the platform sides or not.

This is useful to stop friction slowing a [Collider2D](Collider2D.md) when in contact with a vertical surface when a force is being applied to keep the [Collider2D](Collider2D.md) in contact with the surface. The "sides" are defined as the edges perpendicular to the "top" surface(s) in local-space.
