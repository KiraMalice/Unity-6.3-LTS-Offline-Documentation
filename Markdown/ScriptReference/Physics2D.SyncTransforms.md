---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.SyncTransforms.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.SyncTransforms.html"
source_sha256: 191725247c0974e1ee324d94070ff383bf8d33f4b1b6aa9aaa2020381e68e0aa
---

# [Physics2D](Physics2D.md).SyncTransforms

## Declaration

```csharp
public static void SyncTransforms();
```

### Description

Synchronizes.

When a [Transform](Transform.md) component changes, any [Rigidbody2D](Rigidbody2D.md) or [Collider2D](Collider2D.md) on that [Transform](Transform.md) or its children may need to be repositioned, rotated or scaled depending on the change to the [Transform](Transform.md).
