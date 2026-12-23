---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-Texture2DArray-render-target.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-Texture2DArray-render-target.html"
source_sha256: f467cdec38d422ab9ae5f6a23ed458e5c6af9b98e383847fb3efcd58cd89c9d4
---

# Render to a 2D texture array

To render to a 2D texture array, create a [render texture](render-texture-landing.md) and set the **Dimension** property to **2D Array**.

If you use the [`Graphics.SetRenderTarget`](../ScriptReference/Graphics.SetRenderTarget.md) API, set the `depthSlice` parameter to the slice you want to render to.

If the platform supports geometry shaders, use a geometry shader to render to individual slices, or set `depthSlice` to `-1` to render to all the slices.
