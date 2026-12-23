---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.MonoOrStereoscopicEye.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.MonoOrStereoscopicEye.html"
source_sha256: 6febf70de59043de7ee3dea6366d36fdbbb2a2f78dc62ace388843054733e542
---

# MonoOrStereoscopicEye

enumeration

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

A Camera eye corresponding to the left or right human eye for stereoscopic rendering, or neither for non-stereoscopic rendering.  
  
A single Camera can render both left and right views in a single frame. Therefore, this enum describes which eye the Camera is currently rendering when returned by [Camera.stereoActiveEye](Camera-stereoActiveEye.md) during a rendering callback (such as [Camera.OnRenderImage](Camera.OnRenderImage.md)), or which eye to act on when passed into a function.  
  
The default value is [Camera.MonoOrStereoscopicEye.Left](Camera.MonoOrStereoscopicEye.Left.md), so [Camera.MonoOrStereoscopicEye.Left](Camera.MonoOrStereoscopicEye.Left.md) may be returned by some methods or properties when called outside of rendering if stereoscopic rendering is enabled.

### Properties

| Property | Description |
| --- | --- |
| [Left](Camera.MonoOrStereoscopicEye.Left.md) | Camera eye corresponding to stereoscopic rendering of the left eye. |
| [Right](Camera.MonoOrStereoscopicEye.Right.md) | Camera eye corresponding to stereoscopic rendering of the right eye. |
| [Mono](Camera.MonoOrStereoscopicEye.Mono.md) | Camera eye corresponding to non-stereoscopic rendering. |
