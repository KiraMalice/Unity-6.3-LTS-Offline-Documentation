---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-systemMemorySize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-systemMemorySize.html"
source_sha256: e2ad339d3ba540978e1c5dfe8ad8ba616b029408322e473f51acd1ca19ff818c
---

# [SystemInfo](SystemInfo.md).systemMemorySize

## Declaration

```csharp
public static int systemMemorySize;
```

### Description

Amount of system memory present (Read Only).

This is the approximate amount of system memory in megabytes.  
  
**WebGL**: This function will return the current size of the asm.js/WebAssembly heap. Note that when using WebAssembly, the heap size can increase at run-time if the Unity content memory-usage exceeds the [initial memory size](PlayerSettings.WebGL-memorySize.md).
**Windows Store Apps**: This function is not supported on Windows Store Apps and will always return 0.  
  
Additional resources: [SystemInfo.graphicsMemorySize](SystemInfo-graphicsMemorySize.md).
