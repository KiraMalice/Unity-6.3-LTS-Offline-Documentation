---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-linkerTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-linkerTarget.html"
source_sha256: e1cf722fbbec4e399cf240d1f2f772641344f290684ce5ea9096a78562150577
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).linkerTarget

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static WebGLLinkerTarget linkerTarget;
```

### Description

Allows you to specify the [web build format](WebGLLinkerTarget.md) that is used when you build your project.

You can choose either [asm.js](WebGLLinkerTarget.Asm.md), [WebAssembly](WebGLLinkerTarget.Wasm.md), or [both](WebGLLinkerTarget.Both.md). WebAssembly is the default linker target. asm.js is the legacy format, which should only be used as a run-time fallback or for debugging purposes.
