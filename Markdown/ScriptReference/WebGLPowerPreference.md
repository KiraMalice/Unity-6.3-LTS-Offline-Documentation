---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGLPowerPreference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGLPowerPreference.html"
source_sha256: 1fa93f8f803f6f61b915d65d3af1032b700816a0e2b21732af572ce8d179a24a
---

# WebGLPowerPreference

enumeration

## Declaration

```csharp

```

### Description

An enum containing different power preference hints for the WebGL context.

This enum is used within the WebGL platform to hint to the underlying WebGL implementation how to choose its GPU configuration in multi-gpu systems.

### Properties

| Property | Description |
| --- | --- |
| [Default](WebGLPowerPreference.Default.md) | The WebGL implementation is left to decide which GPU configuration is most suitable. |
| [LowPower](WebGLPowerPreference.LowPower.md) | Requests the WebGL implementation prioritizes power savings. |
| [HighPerformance](WebGLPowerPreference.HighPerformance.md) | Requests the WebGL implementation prioritizes rendering performance. |
