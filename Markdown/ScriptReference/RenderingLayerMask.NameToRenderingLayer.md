---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderingLayerMask.NameToRenderingLayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderingLayerMask.NameToRenderingLayer.html"
source_sha256: e6972a503e3304b2a5f81634e81e0e5316226ca6473e306699da84f0159ed8f3
---

# [RenderingLayerMask](RenderingLayerMask.md).NameToRenderingLayer

## Declaration

```csharp
public static int NameToRenderingLayer(string layerName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerName | Provide a rendering layer name. |

### Returns

**int**
Returns -1 if not found.

### Description

Given a rendering layer name, returns the rendering layer index as defined in the [Tags and Layers manager](../Manual/class-TagManager.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints the name of the rendering layer 1

        Debug.Log(RenderingLayerMask.NameToRenderingLayer("Default"));
    }
}
```
