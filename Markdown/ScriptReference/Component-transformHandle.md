---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-transformHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-transformHandle.html"
source_sha256: 6fc59a9c22bb6dc790f3ea029c6ed0b9fb7712326095022792af0a48fba9bb63
---

# [Component](Component.md).transformHandle

## Declaration

```csharp
public TransformHandle transformHandle;
```

### Description

The [TransformHandle](TransformHandle.md) of this [GameObject](GameObject.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        transformHandle.Translate(1, 1, 1);
    }
}
```
