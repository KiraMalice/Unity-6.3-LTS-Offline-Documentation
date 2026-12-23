---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SurfaceEffector2D-useContactForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SurfaceEffector2D-useContactForce.html"
source_sha256: b6f45d38b5cb3141383a3638678357c085e061e014abaff1387fddf8a6781d44
---

# [SurfaceEffector2D](SurfaceEffector2D.md).useContactForce

## Declaration

```csharp
public bool useContactForce;
```

### Description

Should the impulse force but applied to the contact point?

When true, the force is applied to the contact point which may cause the target to rotate. When off, the force is applied to the center-of-mass, therefore no rotation is produced.
