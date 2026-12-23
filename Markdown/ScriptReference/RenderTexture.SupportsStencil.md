---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.SupportsStencil.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.SupportsStencil.html"
source_sha256: 37c92cd8a5dc343b2b2be6fedc85e98e9bc8f371ddf3c872ae8bccb1173785d0
---

# [RenderTexture](RenderTexture.md).SupportsStencil

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public static bool SupportsStencil(RenderTexture rt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rt | Render texture, or null for main screen. |

### Description

Does a RenderTexture have stencil buffer?

If rt is null, will report the status for the main screen.
