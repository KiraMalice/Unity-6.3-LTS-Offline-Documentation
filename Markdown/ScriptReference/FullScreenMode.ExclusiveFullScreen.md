---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FullScreenMode.ExclusiveFullScreen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FullScreenMode.ExclusiveFullScreen.html"
source_sha256: 0f167ebc90055c1388eb8f20eccdefb5af3b918ccf9c7c4b1260491b155b9509
---

# [FullScreenMode](FullScreenMode.md).ExclusiveFullScreen

## Declaration

```csharp

```

### Description

Windows platforms only. Sets your application so it has sole full-screen use of a display.

Unlike [FullScreenMode.FullScreenWindow](FullScreenMode.FullScreenWindow.md), this mode changes the operating system resolution of the display to match the application's chosen resolution. On platforms other than Windows, this mode falls back to [FullScreenMode.FullScreenWindow](FullScreenMode.FullScreenWindow.md).  
  
**Notes**:

- This mode isn't supported in applications that use Vulkan graphics API.
- Using this mode might negatively affect performance of your application. Consider using other full-screen modes, such as [FullScreenMode.FullScreenWindow](FullScreenMode.FullScreenWindow.md).
- DirectX 11 doesn't support [HDR Output](../Manual/urp/post-processing/hdr-output.md) in this mode. For HDR Output on DirectX 11, use [FullScreenMode.FullScreenWindow](FullScreenMode.FullScreenWindow.md) instead.
- DirectX 12 applications use [borderless fullscreen mode](FullScreenMode.FullScreenWindow.md) by default. Windows optimizes borderless fullscreen applications when Fullscreen Optimizations are enabled in the OS settings. For more information, refer to the [Microsoft documentation](https://devblogs.microsoft.com/directx/demystifying-full-screen-optimizations/).
