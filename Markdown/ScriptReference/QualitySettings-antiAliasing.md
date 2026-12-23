---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-antiAliasing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-antiAliasing.html"
source_sha256: 8c7722c7d798ac6d03c0ee9e5a15d9775bb7cb54f49efc9520c9defa21504967
---

# [QualitySettings](QualitySettings.md).antiAliasing

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static int antiAliasing;
```

### Description

Choose the level of Multi-Sample Anti-aliasing (MSAA) that the GPU performs.

The value indicates the number of samples per pixel. Valid values are 0 (no MSAA), 2, 4, and 8. If the graphics API does not support the value you provide, it uses the next highest supported value.  
  
MSAA is compatible only with Forward rendering. For more information on other types of anti-aliasing and compatibility, see [Post processing](../Manual/PostProcessingOverview.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Set AntiAliasing to use 2x Multisampling
        QualitySettings.antiAliasing = 2;
    }
}
```

Additional resources: [Quality Settings](../Manual/class-QualitySettings.md).
