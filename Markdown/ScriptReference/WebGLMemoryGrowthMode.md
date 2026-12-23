---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGLMemoryGrowthMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGLMemoryGrowthMode.html"
source_sha256: d45fbef417da24e176922a09e758d06845c856249b390627acb04ce19ce1cc4e
---

# WebGLMemoryGrowthMode

enumeration

## Declaration

```csharp

```

### Description

An enum containing different memory growth modes.

This enum is used within the WebGL platform to define how the WASM memory heap grows.

### Properties

| Property | Description |
| --- | --- |
| [None](WebGLMemoryGrowthMode.None.md) | The WASM memory heap has a fixed size. |
| [Linear](WebGLMemoryGrowthMode.Linear.md) | The WASM memory heap is increased by constant increments. |
| [Geometric](WebGLMemoryGrowthMode.Geometric.md) | The WASM memory heap is increased by a geometric factor. |
