---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGL.WasmCodeOptimization.RuntimeSpeedLTO.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGL.WasmCodeOptimization.RuntimeSpeedLTO.html"
source_sha256: fce9cd258da5076701d8cef9fe7a9bed7639865c1017fe3f1cefd1396db8ad9f
---

# [WasmCodeOptimization](WebGL.WasmCodeOptimization.md).RuntimeSpeedLTO

## Declaration

```csharp

```

### Description

Generate Web code that’s optimized for runtime performance, at the expense of taking a longer time to build compared to [WasmCodeOptimization.BuildTimes](WebGL.WasmCodeOptimization.BuildTimes.md). Also enable an additional Link Time Optimizations (LTO) stage.

This option is the same as [WasmCodeOptimization.RuntimeSpeed](WebGL.WasmCodeOptimization.RuntimeSpeed.md) but also enables an additional LTO stage. The LTO stage is also known as Whole Program Optimization. Use this option when compiling shipping builds for deployment to end users.
