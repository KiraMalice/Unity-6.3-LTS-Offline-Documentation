---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.WindowsPlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.WindowsPlayer.html"
source_sha256: 8d5ce531aea73d586ac9b0ee7419c7e0d2b6a0862d53006eaa0d677624d152ec
---

# [RuntimePlatform](RuntimePlatform.md).WindowsPlayer

## Declaration

```csharp

```

### Description

In the player on Windows.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.WindowsPlayer)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
