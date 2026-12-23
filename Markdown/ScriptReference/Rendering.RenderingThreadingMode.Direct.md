---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderingThreadingMode.Direct.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderingThreadingMode.Direct.html"
source_sha256: f474ffea00d1299bbcd0c9dcf017c9bf4993eec769577fe03322ac1eefa64b8b
---

# [RenderingThreadingMode](Rendering.RenderingThreadingMode.md).Direct

## Declaration

```csharp

```

### Description

Use the Direct enum to directly render your application from the main thread.

In this rendering threading mode, the main thread processes your application's high-level code, and directly converts it into the target platform's low-level graphics API commands.   
  
On some platforms you can test this mode by passing the command line argument `-force-gfx-jobs legacy` to an application built with BuildSettings option [BuildOptions.Development](BuildOptions.Development.md).
