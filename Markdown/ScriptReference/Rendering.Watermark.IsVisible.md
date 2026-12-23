---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.Watermark.IsVisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.Watermark.IsVisible.html"
source_sha256: 0c4c4ed393b4ff46c09443d86f64fdec805e9c2dc21cf2ee66342069cf0a506b
---

# [Watermark](Rendering.Watermark.md).IsVisible

## Declaration

```csharp
public static bool IsVisible();
```

### Returns

**bool**
True, if the watermark is visible.

### Description

Returns `true` if the watermark is visible on-screen. Whether the watermark is visible depends on your build settings and Unity plan.

The following code sample checks if the watermark is visible.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Rendering;

public class WatermarkExample : MonoBehaviour
{
    void Start()
    {
        if(Watermark.IsVisible())
        {
            Debug.Log("Watermark is visible in current setup");
        }
    }
}
```
