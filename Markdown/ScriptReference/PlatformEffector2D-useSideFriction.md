---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-useSideFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-useSideFriction.html"
source_sha256: d8c675d3b11d3c2dbd08e357123bbb89abd8264c54e8c60818eb0f316369e61f
---

# [PlatformEffector2D](PlatformEffector2D.md).useSideFriction

## Declaration

```csharp
public bool useSideFriction;
```

### Description

Should friction be used on the platform sides?

When false, a contact on the side uses no friction. When true, any existing friction is used. This is useful to stop friction slowing a [Collider2D](Collider2D.md) when in contact with a vertical surface when a force is being applied to keep the [Collider2D](Collider2D.md) in contact with the surface. The "sides" are defined as the edges perpendicular to the "top" surface(s) in local-space.
