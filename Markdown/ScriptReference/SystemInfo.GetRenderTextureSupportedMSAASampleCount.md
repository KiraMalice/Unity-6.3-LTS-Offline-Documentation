---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.GetRenderTextureSupportedMSAASampleCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.GetRenderTextureSupportedMSAASampleCount.html"
source_sha256: 3e3813e2cd3c379a6d4fcfc912370d4d12586ec72fa078392cf509f9426489de
---

# [SystemInfo](SystemInfo.md).GetRenderTextureSupportedMSAASampleCount

## Declaration

```csharp
public static int GetRenderTextureSupportedMSAASampleCount(RenderTextureDescriptor desc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| desc | The [RenderTextureDescriptor](RenderTextureDescriptor.md) to check. |

### Returns

**int**
If the target platform supports the given MSAA samples count of [RenderTextureDescriptor](RenderTextureDescriptor.md), returns the given MSAA samples count. Otherwise returns a lower fallback MSAA samples count value that the target platform supports.

### Description

Checks if the target platform supports the MSAA samples count in the [RenderTextureDescriptor](RenderTextureDescriptor.md) argument.

Additional resources: [RenderTextureDescriptor](RenderTextureDescriptor.md)
