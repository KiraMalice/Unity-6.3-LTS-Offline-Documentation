---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-additionalShaderChannels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-additionalShaderChannels.html"
source_sha256: f69b38050bb04ae05999c63dc4f86075e372aa2aa86a1b7e3415fab7e8f8e134
---

# [Canvas](Canvas.md).additionalShaderChannels

## Declaration

```csharp
public AdditionalCanvasShaderChannels additionalShaderChannels;
```

### Description

Get or set the mask of additional shader channels to be used when creating the [Canvas](Canvas.md) mesh.

The [Canvas](Canvas.md) will always include Position, Color, and Uv0 shader channels when generating the mesh for a overlay [Canvas](Canvas.md) and will also include Normal and Tangent for ScreenSpace.Camera and World space [Canvas](Canvas.md). These are the optional additional parameters to be copied.

```csharp
using UnityEngine;

public class SetCanvasShaderChannels : MonoBehaviour
{
    public Canvas canvas;

    void Start()
    {
        canvas.additionalShaderChannels |= AdditionalCanvasShaderChannels.Normal;
        canvas.additionalShaderChannels |= AdditionalCanvasShaderChannels.TexCoord1;
        canvas.additionalShaderChannels |= AdditionalCanvasShaderChannels.Tangent;
    }
}
```
