---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BakeProgressState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BakeProgressState.html"
source_sha256: 1f6575c6e70778ae67e88da7e593d8bfd6789317b406856513868d13b5cc61db
---

# BakeProgressState

class in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Provides progress reporting and cancellation support for asynchronous light baking operations.

This class reports progress for ongoing asynchronous bake operations and provides a method to request the cancellation of the operation. It supports work-step based progress tracking and can be shared across multiple operations for unified progress reporting.  
  
BakeProgressState is commonly used with:

- [InputExtraction.PopulateWorld](LightTransport.InputExtraction.PopulateWorld.md) for world population progress.
- [IProbeIntegrator](LightTransport.IProbeIntegrator.md) methods for integration progress tracking.
- Long-running light transport operations that benefit from progress feedback.

The progress state uses a work-step model where the total expected work is set upfront and completed work is incremented as operations progress.

```csharp
// Set up progress tracking for a baking operation
using var progress = new BakeProgressState();
progress.SetTotalWorkSteps(1000);

// Configure integrator to report progress
var integrator = new RadeonRaysProbeIntegrator();
integrator.SetProgressReporter(progress);

// Start integration operation
var integrationTask = Task.Run(() =>
{
    return integrator.IntegrateDirectRadiance(
        context, 0, probeCount, 2048, false, outputBuffer);
});

// Monitor progress and allow cancellation
while (!integrationTask.IsCompleted)
{
    float currentProgress = progress.Progress();
    Debug.Log($"Baking progress: {currentProgress * 100:F1}%");

    // Check for user cancellation
    if (Input.GetKeyDown(KeyCode.Escape))
    {
        progress.Cancel();
        Debug.Log("Cancelling bake operation...");
    }

    await Task.Delay(100);
}

// Check if operation was cancelled
if (progress.WasCancelled())
{
    Debug.Log("Bake operation was cancelled");
}
else
{
    var result = await integrationTask;
    Debug.Log($"Bake completed: {result.type}");
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [BakeProgressState](LightTransport.BakeProgressState-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [Cancel](LightTransport.BakeProgressState.Cancel.md) | Cancel the asynchronous operation. |
| [Dispose](LightTransport.BakeProgressState.Dispose.md) | Dispose the BakeProgressState object. |
| [IncrementCompletedWorkSteps](LightTransport.BakeProgressState.IncrementCompletedWorkSteps.md) | Increments the amount of completed work steps for this progress state. |
| [Progress](LightTransport.BakeProgressState.Progress.md) | Get the progress value. |
| [SetTotalWorkSteps](LightTransport.BakeProgressState.SetTotalWorkSteps.md) | Sets the total amount of work steps for the progress state. Increase the completed work steps using IncrementCompletedWorkSteps. |
| [WasCancelled](LightTransport.BakeProgressState.WasCancelled.md) | Checks whether the work represented by this progress state was cancelled. |
