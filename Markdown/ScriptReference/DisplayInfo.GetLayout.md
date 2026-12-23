---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DisplayInfo.GetLayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DisplayInfo.GetLayout.html"
source_sha256: 9bf86e473908fda99506513ae31c8af64b581bbc84d4e1a0e9b13c309f5db2ca
---

# [DisplayInfo](DisplayInfo.md).GetLayout

## Declaration

```csharp
public static void GetLayout(List<DisplayInfo> displayLayout);
```

### Parameters

| Parameter | Description |
| --- | --- |
| displayLayout | A list to fill with information about connected displays. |

### Description

Retrieves information about the connected displays and populates a list with properties such as display name, resolution, refresh rate, and other relevant attributes.

This function does not allocate managed memory outside of the Editor. You can call this method without generating garbage or triggering the garbage collector. This function is supported only on Windows, macOS, Linux, and embedded platforms.

```csharp
using System.Collections.Generic;
using UnityEngine;

public class DisplayInfoTest : MonoBehaviour
{
    private List<DisplayInfo> displays = new List<DisplayInfo>();

    void Start()
    {
        DisplayInfo.GetLayout(displays);
        Debug.Log("Display count: " + displays.Count);
        Debug.Log("===");
        foreach (var display in displays)
        {
            Debug.Log("Display name: " + display.name);
            Debug.Log("Display width: " + display.width);
            Debug.Log("Display height: " + display.height);
            Debug.Log("===");
        }
    }
}
```
