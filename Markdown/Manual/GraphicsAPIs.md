---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/GraphicsAPIs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/GraphicsAPIs.html"
source_sha256: d5f3bb8519ee88221c1dd47607c3e33987b910b4165b1066030c770ccc19d441
---

# Graphics API support

Choose and configure the graphics API that Unity uses to render your application on each platform you target.

The APIs available depend on the platform you build for, and each platform has a default API that you can override.

The following topics describe each API and its requirements, limitations, and platform compatibility. This information covers native platforms only. For the Web platform, refer to [Web graphics APIs](webgl-graphics.md).

| **Topic** | **Description** |
| --- | --- |
| **[Configure graphics APIs](configure-graphicsAPIs.md)** | Use the default graphics API for a platform, or select an alternative API that the platform supports. |
| **[DirectX](UsingDX11GL3Features.md)** | Set up the DirectX graphics API. |
| **[Metal](Metal.md)** | Understand the requirements of the Metal graphics API, and debug and optimize Metal graphics. |
| **[OpenGL Core](OpenGLCoreDetails.md)** | Understand the requirements, core features, and macOS driver limitations of the OpenGL Core graphics API. |
| **[Vulkan](vulkan.md)** | Understand the platform compatibility and supported features of the Vulkan graphics API. |

## Additional resources

- [Platform development](PlatformSpecific.md)
- [Cross-platform features and considerations](cross-platform-features.md)
- [Graphics performance and profiling](graphics-performance-profiling.md)
- [Xcode Frame Debugger integration](XcodeFrameDebuggerIntegration.md)
