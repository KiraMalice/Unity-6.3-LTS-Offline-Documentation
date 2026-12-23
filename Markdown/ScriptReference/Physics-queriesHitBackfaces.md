---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-queriesHitBackfaces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-queriesHitBackfaces.html"
source_sha256: 5e9619805472f7344c51b4f95683251189b39d7df52dd1f909c9f5e609040abd
---

# [Physics](Physics.md).queriesHitBackfaces

## Declaration

```csharp
public static bool queriesHitBackfaces;
```

### Description

Whether physics queries should hit back-face triangles.

By default, all physics queries such as a raycast or a shape sweep (e.g. SphereCastAll) won't detect hits with back-face triangles.
