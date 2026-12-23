---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.LinuxEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.LinuxEditor.html"
source_sha256: 634dae3c4b93dcf6406f19f3cee9f1d069b3b70cc4d76f0d963de7700ab2f4b2
---

# [RuntimePlatform](RuntimePlatform.md).LinuxEditor

## Declaration

```csharp

```

### Description

In the Unity editor on Linux.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.LinuxEditor)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
