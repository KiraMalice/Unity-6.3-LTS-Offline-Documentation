---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IDevicePerformanceControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IDevicePerformanceControl.html"
source_sha256: a75b91835c5b6885f871acfbdcb2672643ff54cf107a3d4666260e99f4817f4d
---

# IDevicePerformanceControl

interface in
UnityEngine.AdaptivePerformance

## Declaration

```csharp

```

### Description

The device performance control interface handles all control elements related to the device performance. You can
change the [IDevicePerformanceControl.AutomaticPerformanceControl](AdaptivePerformance.IDevicePerformanceControl.AutomaticPerformanceControl.md) settings or retrieve information about the CpuLevel and GpuLevel.

### Properties

| Property | Description |
| --- | --- |
| [AutomaticPerformanceControl](AdaptivePerformance.IDevicePerformanceControl.AutomaticPerformanceControl.md) | When set to true, which is the default value, Adaptive Performance automatically sets CpuLevel and GpuLevel. |
| [CpuLevel](AdaptivePerformance.IDevicePerformanceControl.CpuLevel.md) | The requested CPU performance level. Higher levels typically allow CPU cores to run at higher clock speeds. The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds. Changes are applied once per frame. It is recommended to set the CpuLevel as low as possible to save power. The valid value range is Constants.MinCpuPerformanceLevel, IDevicePerformanceControl.MaxCpuPerformanceLevel]. |
| [CpuPerformanceBoost](AdaptivePerformance.IDevicePerformanceControl.CpuPerformanceBoost.md) | The requested CPU boost mode state. Enabled typically allows CPU cores to run at higher clock speeds. The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds. Changes are applied once per frame. It is recommended to not use a boost often and certainly not continuously to save power. |
| [GpuLevel](AdaptivePerformance.IDevicePerformanceControl.GpuLevel.md) | The requested GPU performance level. Higher levels typically allow the GPU to run at higher clock speeds. The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds. Changes are applied once per frame. It is recommended to set the GpuLevel as low as possible to save power. The valid value range is Constants.MinGpuPerformanceLevel, IDevicePerformanceControl.MaxGpuPerformanceLevel]. |
| [GpuPerformanceBoost](AdaptivePerformance.IDevicePerformanceControl.GpuPerformanceBoost.md) | The requested GPU boost mode state. Enabled typically allows GPU cores to run at higher clock speeds. The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds. Changes are applied once per frame. It is recommended to not use a boost often and certainly not continuously to save power. |
| [MaxCpuPerformanceLevel](AdaptivePerformance.IDevicePerformanceControl.MaxCpuPerformanceLevel.md) | The maximum valid CPU performance level you use with CpuLevel. The minimum value returned is Constants.MinCpuPerformanceLevel. This value does not change after startup is complete. |
| [MaxGpuPerformanceLevel](AdaptivePerformance.IDevicePerformanceControl.MaxGpuPerformanceLevel.md) | The maximum valid GPU performance level you use with GpuLevel. The minimum value returned is Constants.MinGpuPerformanceLevel. This value does not change after startup is complete. |
| [PerformanceControlMode](AdaptivePerformance.IDevicePerformanceControl.PerformanceControlMode.md) | The current PerformanceControlMode. PerformanceControlMode is affected by AutomaticPerformanceControl. |
