---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.IPhonePlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.IPhonePlayer.html"
source_sha256: ba1fa2474cef560ad827f4ac19cb4e0833492000d585ba340fb68ef28dc02cc2
---

# [RuntimePlatform](RuntimePlatform.md).IPhonePlayer

## Declaration

```csharp

```

### Description

In the player on iPhone or iPad devices.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.IPhonePlayer)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
