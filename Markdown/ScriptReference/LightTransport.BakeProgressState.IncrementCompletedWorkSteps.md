---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BakeProgressState.IncrementCompletedWorkSteps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BakeProgressState.IncrementCompletedWorkSteps.html"
source_sha256: aaf0d54bcae9fcbd415a9df618ae5fd6bc736befa05f6e826747f734dc7fab24
---

# [BakeProgressState](LightTransport.BakeProgressState.md).IncrementCompletedWorkSteps

## Declaration

```csharp
public void IncrementCompletedWorkSteps(ulong steps);
```

### Parameters

| Parameter | Description |
| --- | --- |
| steps | Number of work steps to increment by. |

### Description

Increments the amount of completed work steps for this progress state.

Updates the progress by adding the specified number of completed work steps. This method is typically called by the implementation during operation execution to report incremental progress.  
  
The progress percentage is calculated as: completedSteps / totalSteps.  
  
Additional resources: SetTotalWorkSteps for setting the total expected work.

```csharp
// Custom operation with manual progress reporting
using var progress = new BakeProgressState();
progress.SetTotalWorkSteps(100);

for (int i = 0; i < 100; i++)
{
    // Perform some work
    ProcessLightProbe(i);

    // Report progress
    progress.IncrementCompletedWorkSteps(1);

    // Log progress
    float currentProgress = progress.Progress();
    Debug.Log($"Processing: {currentProgress * 100:F0}% complete");

    // Check for cancellation
    if (progress.WasCancelled())
    {
        Debug.Log("Operation cancelled by user");
        break;
    }
}
```
