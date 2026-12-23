---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysProbeIntegrator.SetProgressReporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysProbeIntegrator.SetProgressReporter.html"
source_sha256: ec171e23894b5800f716bdf40f18467992ed16d1fdd35dd8b730b27c6c982552
---

# [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator.md).SetProgressReporter

## Declaration

```csharp
public void SetProgressReporter(LightTransport.BakeProgressState progress);
```

### Parameters

| Parameter | Description |
| --- | --- |
| progress | [BakeProgressState](LightTransport.BakeProgressState.md) tracker to set on the probe integrator. |

### Description

Set progress tracker.

Set a [BakeProgressState](LightTransport.BakeProgressState.md) on the integrator. The integrator will report progress by updating the reporter while the integration is in progress.

```csharp
var integrator = new RadeonRaysProbeIntegrator();		
var progress = new BakeProgressState();
integrator.SetProgressReporter(progress);
```

How to set a progress tracker on a probe integrator.
