---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint-impulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint-impulse.html"
source_sha256: 795b5a030665c13aadc22a6600aacdd51635d0bf540a257e66eacf26126d494a
---

# [ContactPoint](ContactPoint.md).impulse

## Declaration

```csharp
public Vector3 impulse;
```

### Description

The impulse applied to this contact pair to resolve the collision.

To work out the force applied you can divide the impulse by the last frame's fixedDeltaTime.
