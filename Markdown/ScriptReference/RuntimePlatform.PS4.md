---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.PS4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.PS4.html"
source_sha256: 92e08fead4d9065474057a196786b4269d26e109c422e40ec4f6447029d51730
---

# [RuntimePlatform](RuntimePlatform.md).PS4

## Declaration

```csharp

```

### Description

In the player on the Playstation 4.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.PS4)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
