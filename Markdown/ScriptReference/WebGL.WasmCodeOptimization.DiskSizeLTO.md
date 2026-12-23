---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGL.WasmCodeOptimization.DiskSizeLTO.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGL.WasmCodeOptimization.DiskSizeLTO.html"
source_sha256: ef1d338720e3340ca9b09e426441e149f1a460b3004bde83e7d4818406fa3c34
---

# [WasmCodeOptimization](WebGL.WasmCodeOptimization.md).DiskSizeLTO

## Declaration

```csharp

```

### Description

Favor optimizations that minimize build size, at the expense of taking a longer time to build compared to [WasmCodeOptimization.BuildTimes](WebGL.WasmCodeOptimization.BuildTimes.md). Also enable an additional Link Time Optimizations (LTO) stage.

This option is the same as [WasmCodeOptimization.DiskSize](WebGL.WasmCodeOptimization.DiskSize.md) but also enables an additional LTO stage. The LTO stage is also known as Whole Program Optimization. Use this option when compiling shipping builds for deployment to end users.
