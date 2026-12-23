---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.TierSettings-prefer32BitShadowMaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.TierSettings-prefer32BitShadowMaps.html"
source_sha256: fa70415e41211fa60498074a2ca5a1e57e562fe8129b0ea3c0f1701db57f6f4c
---

# [TierSettings](Rendering.TierSettings.md).prefer32BitShadowMaps

## Declaration

```csharp
public bool prefer32BitShadowMaps;
```

### Description

Whether Unity should try to use 32-bit shadow maps, where possible.

Most platforms have a fixed shadow map format that you cannot adjust. These vary in format, and can be 16-bit, 24-bit, or 32-bit, and can also be either float or integer based.  
  
However, when you are targeting PlayStation 4 or platforms using DirectX 11 or DirectX 12, you can choose whether Unity should use a 16-bit or 32-bit float shadow map.  
  
32-bit shadow maps give higher quality shadows than 16-bit, but they will use increased memory and bandwidth on the GPU.  
  
In addition, 32-bit shadow maps can only be used if the [depth buffer](Display-depthBuffer.md) is also set to 32-bit.
