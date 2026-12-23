---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderingLayerMask.RenderingLayerToName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderingLayerMask.RenderingLayerToName.html"
source_sha256: d6f585826ce31350c23516d47693fe1decf36cf315826aa7fd6a771900899af0
---

# [RenderingLayerMask](RenderingLayerMask.md).RenderingLayerToName

## Declaration

```csharp
public static string RenderingLayerToName(int layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer | Provide a layer index. |

### Returns

**string**
Returns empty string if not found.

### Description

Given a rendering layer index, returns the name of the layer as defined in the [Tags and Layers manager](../Manual/class-TagManager.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints the name of the rendering layer 1

        Debug.Log(RenderingLayerMask.RenderingLayerToName(1));
    }
}
```
