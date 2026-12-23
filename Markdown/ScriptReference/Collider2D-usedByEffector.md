---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-usedByEffector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-usedByEffector.html"
source_sha256: 75cf7e6a4369d8bda583f4241906cc73bb62699c8d70c8f9dc3a01fed4dca0b1
---

# [Collider2D](Collider2D.md).usedByEffector

## Declaration

```csharp
public bool usedByEffector;
```

### Description

Whether the collider is used by an attached effector or not.

When checked, the [Collider2D](Collider2D.md) continues to work as a collision or trigger area however it will also be used by any [Effector2D](Effector2D.md) on the same GameObject.
