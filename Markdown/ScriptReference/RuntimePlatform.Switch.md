---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimePlatform.Switch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimePlatform.Switch.html"
source_sha256: 73e3356a70325972397465f170abc4904726f14007598308e25ec01e08e826da
---

# [RuntimePlatform](RuntimePlatform.md).Switch

## Declaration

```csharp

```

### Description

In the player on Nintendo Switch.

Additional resources: [RuntimePlatform](RuntimePlatform.md), [Platform dependent compilation](../Manual/platform-dependent-compilation.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        if (Application.platform == RuntimePlatform.Switch)
            Debug.Log("Do something special here!");
    }
}
```
