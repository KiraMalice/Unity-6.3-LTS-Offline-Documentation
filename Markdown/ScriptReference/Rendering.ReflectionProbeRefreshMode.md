---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ReflectionProbeRefreshMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ReflectionProbeRefreshMode.html"
source_sha256: 40d6d63718c5ef2c0346d6fc5fee8e33dc8e7f595900d48ccce23ce8e3a9ffd8
---

# ReflectionProbeRefreshMode

enumeration

## Declaration

```csharp

```

### Description

An enum describing the way a real-time reflection probe refreshes in the Player.

### Properties

| Property | Description |
| --- | --- |
| [OnAwake](Rendering.ReflectionProbeRefreshMode.OnAwake.md) | Causes the probe to update only on the first frame it becomes visible. The probe will no longer update automatically, however you may subsequently use RenderProbe to refresh the probeAdditional resources: ReflectionProbe.RenderProbe. |
| [EveryFrame](Rendering.ReflectionProbeRefreshMode.EveryFrame.md) | Causes Unity to update the probe's cubemap every frame. Note that updating a probe is very costly. Setting this option on too many probes could have a significant negative effect on frame rate. Use time-slicing to help improve performance.Additional resources: ReflectionProbeTimeSlicingMode. |
| [ViaScripting](Rendering.ReflectionProbeRefreshMode.ViaScripting.md) | Sets the probe to never be automatically updated by Unity while your game is running. Use this to completely control the probe refresh behavior by script.Additional resources: ReflectionProbe.RenderProbe. |
