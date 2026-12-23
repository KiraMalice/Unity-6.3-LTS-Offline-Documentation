---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA-transparentSwapchain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA-transparentSwapchain.html"
source_sha256: df5b350d3af5dc36de07021d8be50580ae7ef1b84bac52e121ca009882150503
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).transparentSwapchain

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool transparentSwapchain;
```

### Description

Sets AlphaMode on the swap chain to DXGI\_ALPHA\_MODE\_PREMULTIPLIED.

This setting is only used for UWP projects that use the XAML build type. By enabling this setting, you will be able to compose Unity content with other XAML content in your application. Note that because the swapchain assumes premultiplied alpha, you may need to make adjustments to your content to achieve the expected output, particularly for transparent content.
