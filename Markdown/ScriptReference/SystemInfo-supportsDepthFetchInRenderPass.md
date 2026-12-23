---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsDepthFetchInRenderPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsDepthFetchInRenderPass.html"
source_sha256: 4ab47caa21b7a1d09c433dd7356bef1075f754de47ea9c29275ec632292fa6b8
---

# [SystemInfo](SystemInfo.md).supportsDepthFetchInRenderPass

## Declaration

```csharp
public static bool supportsDepthFetchInRenderPass;
```

### Description

Indicates whether RenderPass can use its depth attachment as input. (Read Only)

When RenderPass is emulated (e.g. D3D11 or OpenGL Core) this is always possible since the temporary copy will be used. When native RenderPass is used it depends on the platform support; for example Metal disallows reading from depth attachment
