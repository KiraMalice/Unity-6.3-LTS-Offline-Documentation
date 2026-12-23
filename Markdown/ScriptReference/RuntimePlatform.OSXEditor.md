---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.OSXEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.OSXEditor.html"
source_sha256: 1e1a0cfb72e2d529f5edf02eedebd45d748ae101df345c216eb0553670c075c1
---

# [RuntimePlatform](RuntimePlatform.md).OSXEditor

## Declaration

```csharp

```

### Description

In the Unity editor on macOS.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        if (Application.platform == RuntimePlatform.OSXEditor)
        {
            Debug.Log("Do something special here!");
        }
    }
}
```
