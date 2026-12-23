---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTexture-active.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTexture-active.html"
source_sha256: da07ef149702474cdcd3a327a6f1503bacab8d08704da494753d39806f49f553
---

# [GraphicsTexture](Rendering.GraphicsTexture.md).active

## Declaration

```csharp
public static Rendering.GraphicsTexture active;
```

### Description

Currently active graphics texture.

All rendering goes into the active GraphicsTexture.
If the active GraphicsTexture is `null`, everything renders in the main window. If the active render target is a [RenderTexture](RenderTexture.md), `GraphicsTexture.active` returns the [graphicsTexture](Texture-graphicsTexture.md) of [RenderTexture.active](RenderTexture-active.md).  
  
In order to set the active render target to a GraphicsTexture, it must have [GraphicsTextureDescriptorFlags.RenderTarget](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md) enabled in [GraphicsTextureDescriptor.flags](Rendering.GraphicsTextureDescriptor-flags.md) on texture creation.  
  
Setting `GraphicsTexture.active` is the same as calling [Graphics.SetRenderTarget](Graphics.SetRenderTarget.md) with a single GraphicsTexture. Typically
you change or query the active render target when implementing custom graphics effects;
if all you need is to make a Camera render into a texture, then use [Camera.targetTexture](Camera-targetTexture.md) with a [RenderTexture](RenderTexture.md)
instead.  
  
Additional resources: [GraphicsTextureDescriptorFlags.RenderTarget](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md), [Graphics.SetRenderTarget](Graphics.SetRenderTarget.md), [RenderTexture.active](RenderTexture-active.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using System.Collections;

// Get the contents of a GraphicsTexture into a Texture2D
public class ExampleClass : MonoBehaviour
{
    static public Texture2D GetGfxTexPixels(GraphicsTexture gfxTex)
    {
        // Remember currently active render target
        GraphicsTexture currentActiveRT = GraphicsTexture.active;

        // Set the supplied GraphicsTexture as the active one
        GraphicsTexture.active = gfxTex;

        // Create a new Texture2D and read the GraphicsTexture image into it
        Texture2D tex = new Texture2D(gfxTex.descriptor.width, gfxTex.descriptor.height);
        tex.ReadPixels(new Rect(0, 0, tex.width, tex.height), 0, 0);
        tex.Apply();

        // Restore previously active render texture
        GraphicsTexture.active = currentActiveRT;
        return tex;
    }
}
```
