---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-eyeTextureDesc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-eyeTextureDesc.html"
source_sha256: 3ea7fa31d2de4c932a2476fbec9c7409210180d132769d8af9e55c003ad65168
---

# [XRSettings](XR.XRSettings.md).eyeTextureDesc

## Declaration

```csharp
public static RenderTextureDescriptor eyeTextureDesc;
```

### Description

Fetch the eye texture RenderTextureDescriptor from the active stereo device.

If XR is enabled, this returns a RenderTexureDescriptor configured by the stereo device. This greatly simplifies the process of generating temporary render textures for stereo rendering.  
  
Additional resources: [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).
