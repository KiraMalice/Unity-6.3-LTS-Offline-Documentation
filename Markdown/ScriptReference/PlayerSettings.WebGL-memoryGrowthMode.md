---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-memoryGrowthMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-memoryGrowthMode.html"
source_sha256: a1447bdb326ae3443c4182e8dbae1aefd22b96420a2656c1f92fa889f6f67f47
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).memoryGrowthMode

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static WebGLMemoryGrowthMode memoryGrowthMode;
```

### Description

The growth mode for WASM heap memory.

The growth mode controls at which rate WASM heap memory grows if more memory is allocated than what is currently available (Recommended default: Geometric). The growth mode None results in a fixed heap memory size. The growth mode Linear increases the heap by a constant amount. The growth mode Geometric increases the heap by a given percentage.
