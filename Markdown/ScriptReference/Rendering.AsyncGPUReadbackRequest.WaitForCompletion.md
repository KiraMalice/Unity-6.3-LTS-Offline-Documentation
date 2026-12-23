---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadbackRequest.WaitForCompletion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadbackRequest.WaitForCompletion.html"
source_sha256: 88d54774f67aaee43360a905d0179dfc74aff5a7c8e60b8957054dc276fb9afa
---

# [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md).WaitForCompletion

## Declaration

```csharp
public void WaitForCompletion();
```

### Description

Waits for completion of the request.

Calling [AsyncGPUReadbackRequest.done](Rendering.AsyncGPUReadbackRequest-done.md) on the request after this call, will always result in true whether the request has completed successfully or not.
[AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) can be used to find out whether this request has been successful.
Since WaitForCompletion stalls both GPU and CPU, calling this function will result in a large performance hit and should be used sparingly.
