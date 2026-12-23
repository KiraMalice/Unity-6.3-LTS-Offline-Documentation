---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.GetRenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.GetRenderTexture.html"
source_sha256: bb8d7117ceaf4100f5192d9bff2daa9398188c1fe43bd4a2bfb086bd757b0b51
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).GetRenderTexture

## Declaration

```csharp
public RenderTexture GetRenderTexture(uint unityXrRenderTextureId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unityXrRenderTextureId | The ID number identifying the render texture. |

### Returns

**RenderTexture**
The managed UnityEngine.RenderTexture instance associated with the UnityXRRenderTextureID.

### Description

Given the UnityXRRenderTextureID returned by IUnityXRDisplayInterface::CreateTexture, return the managed UnityEngine.RenderTexture instance.
