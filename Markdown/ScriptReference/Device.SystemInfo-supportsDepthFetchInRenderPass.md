---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Device.SystemInfo-supportsDepthFetchInRenderPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Device.SystemInfo-supportsDepthFetchInRenderPass.html"
source_sha256: 33c0eafcaadd12323c16e3aa866c8b01e5c77fe455a8cbc3b047ffb03ebc89c2
---

# [SystemInfo](Device.SystemInfo.md).supportsDepthFetchInRenderPass

## Declaration

```csharp
public static bool supportsDepthFetchInRenderPass;
```

### Description

Indicates whether RenderPass can use its depth attachment as input. (Read Only)

When RenderPass is emulated (e.g. D3D11 or OpenGL Core) this is always possible since the temporary copy will be used. When native RenderPass is used it depends on the platform support; for example Metal disallows reading from depth attachment.
