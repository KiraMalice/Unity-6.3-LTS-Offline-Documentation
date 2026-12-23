---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.DefaultFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.DefaultFormat.html"
source_sha256: 475fd96eae5db38a34dd4948f364b2e09411151dea91f1c5535d3b1aabe04c05
---

# DefaultFormat

enumeration

## Declaration

```csharp

```

### Description

Use a default format to create either Textures or RenderTextures from scripts based on platform specific capability.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Create a new texture and assign it to the material of the renderer.
        Texture2D texture = new Texture2D(1, 1, DefaultFormat.LDR, TextureCreationFlags.None);
        GetComponent<Renderer>().material.mainTexture = texture;
    }
}
```

Each graphics card may not support all usages across formats. Use [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md) to check which usages the graphics card supports.  
  
Additional resources: [SystemInfo.GetGraphicsFormat](SystemInfo.GetGraphicsFormat.md), [Texture2D](Texture2D.md), [texture assets](../Manual/Textures.md).

### Properties

| Property | Description |
| --- | --- |
| [LDR](Experimental.Rendering.DefaultFormat.LDR.md) | Represents the default platform-specific LDR format. If the project uses the linear rendering mode, the actual format is sRGB. If the project uses the gamma rendering mode, the actual format is UNorm. |
| [HDR](Experimental.Rendering.DefaultFormat.HDR.md) | Represents the default platform specific HDR format. |
| [DepthStencil](Experimental.Rendering.DefaultFormat.DepthStencil.md) | Represents the default platform-specific depth stencil format. |
| [Shadow](Experimental.Rendering.DefaultFormat.Shadow.md) | Represents the default platform specific shadow format. |
| [Video](Experimental.Rendering.DefaultFormat.Video.md) | Represents the default platform specific video format. |
