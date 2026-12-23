---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.WindowsEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.WindowsEditor.html"
source_sha256: d7ba760c44309611a5e1550f64e906bfc47468a713e4e095c880dce9f0d0813b
---

# [RuntimePlatform](RuntimePlatform.md).WindowsEditor

## Declaration

```csharp

```

### Description

In the Unity editor on Windows.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.WindowsEditor)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
