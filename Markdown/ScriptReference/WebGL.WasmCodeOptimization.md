---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGL.WasmCodeOptimization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGL.WasmCodeOptimization.html"
source_sha256: 3901ab793e5fe5288ad4e026aa90e5acb11be12c6eda210fa2b8ac2953c9099f
---

# WasmCodeOptimization

enumeration

## Declaration

```csharp

```

### Description

Options for the optimization mode to use for compiling Web code.

This enum provides optimization settings for WebAssembly (Wasm) code in Unity Web builds, enabling developers to balance file size, runtime performance, and build speed depending on their needs.

```csharp
using UnityEditor;

class WebOptimizer
{
    [MenuItem("Example/Optimize For Disk Size")]
    static void OptimizeForDiskSize()
    {
#if UNITY_WEBGL
    // Set code optimization setting to optimize for disk size
    UnityEditor.WebGL.UserBuildSettings.codeOptimization = UnityEditor.WebGL.WasmCodeOptimization.DiskSize;
    // You will find the setting applied now in File > Build Settings > Web > Web Settings
#endif
}
}
```

### Properties

| Property | Description |
| --- | --- |
| [RuntimeSpeed](WebGL.WasmCodeOptimization.RuntimeSpeed.md) | Generate Web code that’s optimized for runtime performance, at the expense of taking a longer time to build compared to WasmCodeOptimization.BuildTimes. |
| [RuntimeSpeedLTO](WebGL.WasmCodeOptimization.RuntimeSpeedLTO.md) | Generate Web code that’s optimized for runtime performance, at the expense of taking a longer time to build compared to WasmCodeOptimization.BuildTimes. Also enable an additional Link Time Optimizations (LTO) stage. |
| [DiskSize](WebGL.WasmCodeOptimization.DiskSize.md) | Favor optimizations that minimize build size, at the expense of taking a longer time to build compared to WasmCodeOptimization.BuildTimes. |
| [DiskSizeLTO](WebGL.WasmCodeOptimization.DiskSizeLTO.md) | Favor optimizations that minimize build size, at the expense of taking a longer time to build compared to WasmCodeOptimization.BuildTimes. Also enable an additional Link Time Optimizations (LTO) stage. |
| [BuildTimes](WebGL.WasmCodeOptimization.BuildTimes.md) | Generate Web code that takes the least amount of time to build. |
