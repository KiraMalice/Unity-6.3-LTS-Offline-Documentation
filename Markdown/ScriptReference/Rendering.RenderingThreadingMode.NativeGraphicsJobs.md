---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderingThreadingMode.NativeGraphicsJobs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderingThreadingMode.NativeGraphicsJobs.html"
source_sha256: 4680cba383d911a7c57bb2b66127baacca5d34060a8cbe2e17e68a72d250d373
---

# [RenderingThreadingMode](Rendering.RenderingThreadingMode.md).NativeGraphicsJobs

## Declaration

```csharp

```

### Description

Main thread generates intermediate graphics commands. Render thread converts them into low-level platform API graphics commands. Render thread can also dispatch graphics jobs to several worker threads.

In this mode, the main thread processes the application's high-level code and issue an intermediate representation of the required graphics commands for some of it.  
The main thread can also issue "Graphics Jobs" commands that describe bigger chunks of the high-level code.  
  
The separate render thread reads the intermediate graphics commands and the "graphics jobs" commands.   
Similarly to [RenderingThreadingMode.MultiThreaded](Rendering.RenderingThreadingMode.MultiThreaded.md), the render thread converts the intermediate graphics commands into the platform's low-level graphics API commands.   
In addition, the render thread dispatches the "Graphics Jobs" commands to several other worker threads. In parallel, the worker threads will convert the graphics jobs into the platform's low-level graphics API commands.   
  
On some platforms this mode can be tested by passing command line argument `-force-gfx-jobs native` to an application built with BuildSettings option [BuildOptions.Development](BuildOptions.Development.md) .
