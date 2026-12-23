---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-threadsSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-threadsSupport.html"
source_sha256: 9a081e4802ca38b6f6302557269f1d879ab99144d584336910bc601f5518f0c3
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).threadsSupport

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool threadsSupport;
```

### Description

Multithreading support in WebGL.

When enabled, Unity generates a WebGL build with multithreading support enabled. The generated content requires a browser that supports WebAssembly threads (SharedArrayBuffer).
Currently, multithreaded WebGL builds only enable multithreading on the native C/C++ language level. Multithreading C# code is not yet available.
