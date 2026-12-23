---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-transform.html"
source_sha256: f39813804be658c3c14971d13fdefd5157c5f0afab76b95fe0e88b1b50a72798
---

# [GameObject](GameObject.md).transform

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public Transform transform;
```

### Description

The Transform attached to the GameObject (Read Only).

Every GameObject has a [Transform](Transform.md) component attached to it on creation, which cannot be removed.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        gameObject.transform.Translate(1, 1, 1);
    }
}
```
