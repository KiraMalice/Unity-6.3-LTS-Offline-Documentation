---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.SupportsTypedUAVShaderLoadStoreOnGraphicsFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.SupportsTypedUAVShaderLoadStoreOnGraphicsFormat.html"
source_sha256: bd9a48cd833f828e9b0b9f506c60aa56f71a067371be82f43fcf03552ef907a5
---

# [SystemInfo](SystemInfo.md).SupportsTypedUAVShaderLoadStoreOnGraphicsFormat

## Declaration

```csharp
public static bool SupportsTypedUAVShaderLoadStoreOnGraphicsFormat(Experimental.Rendering.GraphicsFormat graphicsFormat,
bool isLoad);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graphicsFormat | The format to look up. |
| isLoad | True for "load" operation check, false for "store" operation check. Some formats on some hardware can support one but not another. |

### Returns

**bool**
True if the hardware supports the format for typed UAV load/store.

### Description

Tests if a [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) can be used for typed UAV shader load/store on current hardware.

D3D11/D3D12 are more restrictive (https://learn.microsoft.com/en-us/windows/win32/direct3d12/typed-unordered-access-view-loads#supported-formats-and-api-calls) than other APIs for typed UAV load/store operations.
When a user wants to read/write to a RWTexture of a specific format, such as [GraphicsFormat.R32G32\_SFloat](Experimental.Rendering.GraphicsFormat.R32G32_SFloat.md), in a shader, D3D can silently produce incorrect results on some hardware (i.e., integrated Intel GPUs).
This function can be used to prevent such behavior on D3D. Other APIs are either less restrictive or do not have typed shader syntax for RW textures; this function just returns `true` on those APIs if the format supports [GraphicsFormatUsage.LoadStore](Experimental.Rendering.GraphicsFormatUsage.LoadStore.md).
