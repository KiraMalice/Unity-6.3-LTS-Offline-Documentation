---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-active.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-active.html"
source_sha256: 56fb64e5978ab60da01c96a309bd2b0fc6841e41b8994f9af691256bbfa6a3bd
---

# [RenderTexture](RenderTexture.md).active

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public static RenderTexture active;
```

### Description

Currently active render texture.

All rendering goes into the active RenderTexture.
If the active RenderTexture is `null` everything is rendered in the main window.  
  
Setting [RenderTexture.active](RenderTexture-active.md) is the same as calling [Graphics.SetRenderTarget](Graphics.SetRenderTarget.md). Typically
you change or query the active render texture when implementing custom graphics effects;
if all you need is to make a Camera render into a texture then use [Camera.targetTexture](Camera-targetTexture.md)
instead.  
  
When a RenderTexture becomes active its hardware rendering context is automatically created if
it hasn't been created already.  
  
Additional resources: [Graphics.SetRenderTarget](Graphics.SetRenderTarget.md), [GraphicsTexture.active](Rendering.GraphicsTexture-active.md).

```csharp
using UnityEngine;
using System.Collections;

// Get the contents of a RenderTexture into a Texture2D
public class ExampleClass : MonoBehaviour
{
    static public Texture2D GetRTPixels(RenderTexture rt)
    {
        // Remember currently active render texture
        RenderTexture currentActiveRT = RenderTexture.active;

        // Set the supplied RenderTexture as the active one
        RenderTexture.active = rt;

        // Create a new Texture2D and read the RenderTexture image into it
        Texture2D tex = new Texture2D(rt.width, rt.height);
        tex.ReadPixels(new Rect(0, 0, tex.width, tex.height), 0, 0);
        tex.Apply();

        // Restore previously active render texture
        RenderTexture.active = currentActiveRT;
        return tex;
    }
}
```
