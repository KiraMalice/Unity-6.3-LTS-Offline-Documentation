---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IProbeIntegrator.SetProgressReporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IProbeIntegrator.SetProgressReporter.html"
source_sha256: 184c46ad5fc683fdbd3e90b9a4f465f05a778cd29039ebb6ffd51238ecf7bb4b
---

# [IProbeIntegrator](LightTransport.IProbeIntegrator.md).SetProgressReporter

## Declaration

```csharp
public void SetProgressReporter(LightTransport.BakeProgressState progress);
```

### Parameters

| Parameter | Description |
| --- | --- |
| progress | Progress state object that will receive updates during integration. |

### Description

Configures progress tracking for integration operations.

Sets up progress reporting for long-running integration operations. The integrator updates the progress state during execution, allowing external systems to display progress information and handle cancellation requests.  
  
The progress reporter provides:

- Completion percentage (0.0 to 1.0).
- Ability to cancel operations.
- Work step tracking for detailed progress.

Additional resources: [BakeProgressState.Progress](LightTransport.BakeProgressState.Progress.md), [BakeProgressState.Cancel](LightTransport.BakeProgressState.Cancel.md).

```csharp
var integrator = new RadeonRaysProbeIntegrator();
using var progress = new BakeProgressState();
integrator.SetProgressReporter(progress);

// Start integration in background
var integrationTask = Task.Run(() =>
{
    return integrator.IntegrateDirectRadiance(context, 0, 1000, 2048, false, outputBuffer);
});

// Monitor progress
while (!integrationTask.IsCompleted)
{
    float currentProgress = progress.Progress();
    Debug.Log($"Integration progress: {currentProgress * 100:F1}%");

    // Allow user to cancel
    if (userRequestedCancel)
    {
        progress.Cancel();
    }

    await Task.Delay(100);
}

var result = await integrationTask;
```
