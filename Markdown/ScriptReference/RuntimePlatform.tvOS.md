---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.tvOS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.tvOS.html"
source_sha256: eeb20809baa806ce88746dd9c28a4cbbf436717ae6fa40e24721b3b0f92bbcce
---

# [RuntimePlatform](RuntimePlatform.md).tvOS

## Declaration

```csharp

```

### Description

In the player on the Apple's tvOS.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.tvOS)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
