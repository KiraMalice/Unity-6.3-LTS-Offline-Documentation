---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureFormat.Shadowmap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureFormat.Shadowmap.html"
source_sha256: 51970e76401188a08f19dcb98c87e8d9dbb0280802012fbbec2f5fc4abebe63b
---

# [RenderTextureFormat](RenderTextureFormat.md).Shadowmap

## Declaration

```csharp

```

### Description

A native shadowmap render texture format.

This represents a format for which the GPU can automatically do shadowmap comparisons
for. Unity uses this format internally for shadows, when supported. Note that some
platforms or GPUs do not support Shadowmap format, in which case shadows
end up using [RenderTextureFormat.Depth](RenderTextureFormat.Depth.md) format.  
  
Additional resources: [RenderTexture](RenderTexture.md) class, [SystemInfo.SupportsRenderTextureFormat](SystemInfo.SupportsRenderTextureFormat.md).
