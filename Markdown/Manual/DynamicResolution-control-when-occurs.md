---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/DynamicResolution-control-when-occurs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/DynamicResolution-control-when-occurs.html"
source_sha256: 614844a723af106ef4f46a3bb7af5890df18f35a4b482c09328235aad6d4c96d
---

# Control when Dynamic Scaling happens

The `ScalableBufferManager.ResizeBuffers` function immediately scales render textures when called. However, you can modify this behavior by using the `DynamicallyScalableExplicit` flag. Render textures marked with `DynamicallyScalableExplicit` will scale when you call `RenderTexture.ApplyDynamicScale`, instead of being automatically scaled when `ScalableBufferManager.ResizeBuffers` is called. Scaling causes render texture contents to be invalidated, so you must use `DynamicallyScalableExplicit` and `RenderTexture.ApplyDynamicScale` to ensure render texture data persists through scale factor changes.

For instance, temporal anti-aliasing improves the visual quality of the current frame by reusing data from previous frames. If the dynamic resolution scale factor changes between frames, you need to preserve the previous frame’s data. You can achieve this by marking the render textures containing this data with `DynamicallyScalableExplicit`, allowing them to remain valid even after calling `ScalableBufferManager.ResizeBuffers`. You only need to resize the current frame’s render texture using `RenderTexture.ApplyDynamicScale`, ensuring the previous frame’s render texture remains valid for sampling.
