---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderingThreadingMode.NativeGraphicsJobsSplitThreading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderingThreadingMode.NativeGraphicsJobsSplitThreading.html"
source_sha256: eed7dd7d31d3250532e84d15c321222498d7b93ab5faf62de63216cefb38448b
---

# [RenderingThreadingMode](Rendering.RenderingThreadingMode.md).NativeGraphicsJobsSplitThreading

## Declaration

```csharp

```

### Description

Generates intermediate graphics commands via several worker threads and render thread dispatches several worker threads to convert them into low-level platform API graphics commands.

In this mode, the main thread processes the application's high-level code and issues an intermediate representation of the required graphics commands for some of it.  
The main thread can also dispatch Graphics Jobs commands that describe bigger chunks of the high-level code, to several other worker threads.  
  
The separate render thread reads the intermediate graphics commands and the "graphics jobs" commands.   
Similar to [RenderingThreadingMode.MultiThreaded](Rendering.RenderingThreadingMode.MultiThreaded.md), the render thread converts the intermediate graphics commands into the platform's low-level graphics API commands.   
The render thread dispatches Graphics Jobs commands to several worker threads, which convert them into low-level graphics API commands in parallel.   
  
On some platforms this mode can be tested by passing command line argument `-force-gfx-jobs split` to an application built with BuildSettings option [BuildOptions.Development](BuildOptions.Development.md).  
  
**Note:** `RenderingThreadingMode.NativeGraphicsJobsSplitThreading` is supported only on DX12, Metal, Vulkan, PlayStation®4, and PlayStation®5.
