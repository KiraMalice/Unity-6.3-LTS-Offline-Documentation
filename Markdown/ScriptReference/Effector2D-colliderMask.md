---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Effector2D-colliderMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Effector2D-colliderMask.html"
source_sha256: 66b00375e0578bd22b27505c343bbec7b2fbf10517faacb43284bebe52afe4bd
---

# [Effector2D](Effector2D.md).colliderMask

## Declaration

```csharp
public int colliderMask;
```

### Description

The mask used to select specific layers allowed to interact with the effector.

Any [Collider2D](Collider2D.md) used by the effector will only interact with colliders on the specified layers. The layer of this GameObject will not be used by these colliders.
