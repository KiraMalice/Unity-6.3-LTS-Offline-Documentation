---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-stereoActiveEye.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-stereoActiveEye.html"
source_sha256: 5ea96e28f54462a6cf8b3da667e2c7d54e2e12d09bd742eb2d4d2df4bfb2a9a7
---

# [Camera](Camera.md).stereoActiveEye

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Camera.MonoOrStereoscopicEye stereoActiveEye;
```

### Description

Returns the eye that is currently rendering.
If called when stereo is not enabled it will return [Camera.MonoOrStereoscopicEye.Mono](Camera.MonoOrStereoscopicEye.Mono.md).  
If called during a camera rendering callback such as [OnRenderImage](Camera.OnRenderImage.md) it will return the currently rendering eye.  
If called outside of a rendering callback and stereo is enabled, it will return the default eye which is [Camera.MonoOrStereoscopicEye.Left](Camera.MonoOrStereoscopicEye.Left.md).
