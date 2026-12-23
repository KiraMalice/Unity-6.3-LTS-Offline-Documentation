---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-stencilFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-stencilFormat.html"
source_sha256: 7102c126b2ec173268e504dfc9b6c69a73b763509063e0dadb29ef3f3b142843
---

# [RenderTexture](RenderTexture.md).stencilFormat

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public Experimental.Rendering.GraphicsFormat stencilFormat;
```

### Description

The format of the stencil data that you can encapsulate within a RenderTexture.  
  
Specifying this property creates a stencil element for the RenderTexture and sets its format.
This allows for stencil data to be bound as a Texture to all shader types for the platforms that support it.
This property does not specify the format of the stencil buffer, which is constrained by the depth buffer format specified in [RenderTexture.depth](RenderTexture-depth.md).  
  
Currently, most platforms only support `R8_UInt` (DirectX11, DirectX12).

Additional resources: [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md), [RenderTexture.depth](RenderTexture-depth.md).
