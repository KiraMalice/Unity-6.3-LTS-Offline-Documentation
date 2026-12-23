---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderingThreadingMode.SingleThreaded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderingThreadingMode.SingleThreaded.html"
source_sha256: dffe4a5583befa5a1473fd8eff381f38d8b5ecf981d38f9fb4a3b916b0fd4b61
---

# [RenderingThreadingMode](Rendering.RenderingThreadingMode.md).SingleThreaded

## Declaration

```csharp

```

### Description

Use SingleThreaded for internal debugging. It uses only a single thread to simulate [RenderingThreadingMode.MultiThreaded](Rendering.RenderingThreadingMode.MultiThreaded.md).

In this mode, the main thread processes the application's high-level code through an internal class **GfxDeviceClient** that issues an intermediate representation of all the required graphics commands.  
Those intermediate graphics commands are forwarded to a separate internal class **GfxDevice[Platform]** that converts them into the platform's low-level graphics API commands.   
  
On some platforms you can test this mode by passing the command line argument `-force-gfx-st` to an application built with BuildSettings option [BuildOptions.Development](BuildOptions.Development.md).
