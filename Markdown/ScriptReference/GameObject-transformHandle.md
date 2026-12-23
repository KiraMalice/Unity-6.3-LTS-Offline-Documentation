---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-transformHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-transformHandle.html"
source_sha256: 68311a4fc9193a93c7a4d96adfe9559bcd1d6ea9f52eb6c976940ed547f7e6c2
---

# [GameObject](GameObject.md).transformHandle

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public TransformHandle transformHandle;
```

### Description

The TransformHandle of the GameObject (Read Only).

Every GameObject has a [TransformHandle](TransformHandle.md), which cannot be removed.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        gameObject.transformHandle.Translate(1, 1, 1);
    }
}
```
