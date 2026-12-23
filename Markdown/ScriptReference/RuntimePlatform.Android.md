---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.Android.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.Android.html"
source_sha256: 89d09d9772c06f93eb88fc43d0bb6f5841b933c060af1e824c02e84a4954664b
---

# [RuntimePlatform](RuntimePlatform.md).Android

## Declaration

```csharp

```

### Description

In the player on Android devices.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.Android)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
