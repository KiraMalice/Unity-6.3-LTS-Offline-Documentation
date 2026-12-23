---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BakeProgressState.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BakeProgressState.Cancel.html"
source_sha256: 86121e21d0a5e0a5ad41c1e8daa0d452a2c5406b2bdcf8186523b930fea155fa
---

# [BakeProgressState](LightTransport.BakeProgressState.md).Cancel

## Declaration

```csharp
public void Cancel();
```

### Description

Cancel the asynchronous operation.

Requests cancellation of any ongoing operations that use this progress state. This method returns immediately and the operation is cancelled once the implementation has a chance to react to the request and terminate the operation.  
  
**Cancellation Behavior:**  
  
 - The cancellation request is cooperative - operations must check for cancellation.
- Not all operations support cancellation.
- Cancellation may take time to take effect.
- Use WasCancelled to check if cancellation was requested.  
  
**Note:** This method only requests cancellation; it does not force immediate termination.

```csharp
// Set up cancellable baking operation
using var progress = new BakeProgressState();
var integrator = new RadeonRaysProbeIntegrator();
integrator.SetProgressReporter(progress);

// Start long-running operation
var bakeTask = Task.Run(() =>
{
    return integrator.IntegrateIndirectRadiance(
        context, 0, 10000, 4096, false, outputBuffer);
});

// Allow user to cancel with UI button
cancelButton.onClick.AddListener(() =>
{
    progress.Cancel();
    statusText.text = "Cancelling...";
});

// Wait for completion or cancellation
var result = await bakeTask;
if (progress.WasCancelled())
{
    statusText.text = "Bake was cancelled";
}
```
