---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceBottleneck.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceBottleneck.html"
source_sha256: d2bab08d790f102ef0d80aedbf42e36fded3a23f06d85988cc74f3c5942e01a5
---

# PerformanceBottleneck

enumeration

## Declaration

```csharp

```

### Description

The performance bottleneck enum describes what is currently limiting the system.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](AdaptivePerformance.PerformanceBottleneck.Unknown.md) | Framerate bottleneck is unknown. |
| [CPU](AdaptivePerformance.PerformanceBottleneck.CPU.md) | Framerate is limited by CPU processing. |
| [GPU](AdaptivePerformance.PerformanceBottleneck.GPU.md) | Framerate is limited by GPU processing. |
| [TargetFrameRate](AdaptivePerformance.PerformanceBottleneck.TargetFrameRate.md) | Framerate is limited by Application.targetFrameRate. In this case, you should consider lowering the application's performance requirements (see IDevicePerformanceControl.AutomaticPerformanceControl). |
