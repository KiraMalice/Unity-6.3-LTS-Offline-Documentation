---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceControlMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceControlMode.html"
source_sha256: 57e84d10f04fb45dc652236bfa96c371df0b2049e1a3bc1c3449da5a19f5a3ea
---

# PerformanceControlMode

enumeration

## Declaration

```csharp

```

### Description

Enum used to describe the performance control mode used by Adaptive Performance. Can be read from [IDevicePerformanceControl.PerformanceControlMode](AdaptivePerformance.IDevicePerformanceControl.PerformanceControlMode.md).

### Properties

| Property | Description |
| --- | --- |
| [Automatic](AdaptivePerformance.PerformanceControlMode.Automatic.md) | Adaptive Performance controls performance levels automatically (default). This mode is enabled by setting IDevicePerformanceControl.AutomaticPerformanceControl to true. |
| [Manual](AdaptivePerformance.PerformanceControlMode.Manual.md) | You can control performance levels via IDevicePerformanceControl.CpuLevel and IDevicePerformanceControl.GpuLevel. This mode is enabled by setting IDevicePerformanceControl.AutomaticPerformanceControl to false. |
| [System](AdaptivePerformance.PerformanceControlMode.System.md) | The operating system controls performance levels. This happens if manual control is not supported or if the system is in a thermal throttling state, at which point the operating system takes over control automatically. |
