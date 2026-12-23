---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.OSXPlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.OSXPlayer.html"
source_sha256: 85f62f70adea851d7983a0c19b67ef77ea60c741cc29609c9394e8b32aa31da9
---

# [RuntimePlatform](RuntimePlatform.md).OSXPlayer

## Declaration

```csharp

```

### Description

In the player on macOS.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.OSXPlayer)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
