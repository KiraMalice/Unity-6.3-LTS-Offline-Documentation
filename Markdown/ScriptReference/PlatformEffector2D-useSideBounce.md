---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-useSideBounce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-useSideBounce.html"
source_sha256: d78f73b25273804b5b9fca1b97ec178d9b4221134848dde0767d9cf5c8c39942
---

# [PlatformEffector2D](PlatformEffector2D.md).useSideBounce

## Declaration

```csharp
public bool useSideBounce;
```

### Description

Should bounce be used on the platform sides?

When false, a contact on the sides uses no bounce. When true, any existing bounce is used. This is useful to stop bouncing of a [Collider2D](Collider2D.md) when in contact with a vertical surface. The "sides" are defined as the edges perpendicular to the "top" surface(s) in local-space.
