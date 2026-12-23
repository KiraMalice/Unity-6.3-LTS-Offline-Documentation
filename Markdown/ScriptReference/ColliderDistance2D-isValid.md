---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColliderDistance2D-isValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColliderDistance2D-isValid.html"
source_sha256: 93b18dec05c23618e1fec9b41dee8454925f12f2721c8b391b248e6d06a2ab62
---

# [ColliderDistance2D](ColliderDistance2D.md).isValid

## Declaration

```csharp
public bool isValid;
```

### Description

Gets whether the distance is valid or not.

When a function returns a [ColliderDistance2D](ColliderDistance2D.md) struct, it may not be valid because the [Collider2D](Collider2D.md) used as distance references were not valid in some way due to them being disabled or not having any valid shapes. This property indicates whether the other distance properties can be used and are valid or not.  
  
Additional resources: [Physics2D.Distance](Physics2D.Distance.md), [Collider2D.Distance](Collider2D.Distance.md) and [Rigidbody2D.Distance](Rigidbody2D.Distance.md).
