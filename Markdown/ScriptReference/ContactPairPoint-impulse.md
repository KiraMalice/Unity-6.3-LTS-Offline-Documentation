---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairPoint-impulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairPoint-impulse.html"
source_sha256: 3bf4baf3cd3c6f9c994d59912cbaf989c556558d8ff3d9d7f839b00b65e7ce5d
---

# [ContactPairPoint](ContactPairPoint.md).impulse

## Declaration

```csharp
public Vector3 impulse;
```

### Description

The impulse applied to this contact pair to resolve the collision.

To work out the force applied you can divide the impulse by the last frame's simulation time step.
