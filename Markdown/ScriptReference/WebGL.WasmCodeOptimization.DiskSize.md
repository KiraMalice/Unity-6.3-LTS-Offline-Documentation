---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGL.WasmCodeOptimization.DiskSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGL.WasmCodeOptimization.DiskSize.html"
source_sha256: 3fb9439e122ddee796767b051c8a5df93cb7d00f0c99a50582290ded7d33a64a
---

# [WasmCodeOptimization](WebGL.WasmCodeOptimization.md).DiskSize

## Declaration

```csharp

```

### Description

Favor optimizations that minimize build size, at the expense of taking a longer time to build compared to [WasmCodeOptimization.BuildTimes](WebGL.WasmCodeOptimization.BuildTimes.md).

It’s recommended to select this option when targeting mobile web browsers that might have limits on the size of WebAssembly files that can be loaded. Smaller disk sizes generally result in shorter page startup times.
