---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-touchSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-touchSupported.html"
source_sha256: c0fbf81de6b89074408d39706b2f5cac0d6238163de275e8053a8059931ab55b
---

# [Input](Input.md).touchSupported

## Declaration

```csharp
public static bool touchSupported;
```

### Description

Returns whether the device on which application is currently running supports touch input.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Rather than checking the platform, use this property to determine whether your game should expect touch input, as some platforms can support multiple input methods.
