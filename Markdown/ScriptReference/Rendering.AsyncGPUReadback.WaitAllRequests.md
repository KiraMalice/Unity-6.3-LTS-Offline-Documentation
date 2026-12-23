---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadback.WaitAllRequests.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadback.WaitAllRequests.html"
source_sha256: b932f754effa89c35f2de6575b45c55e2105dbf9d6888237f94d7cc8cecc2764
---

# [AsyncGPUReadback](Rendering.AsyncGPUReadback.md).WaitAllRequests

## Declaration

```csharp
public static void WaitAllRequests();
```

### Description

Waits until the completion of every request.

If you call [AsyncGPUReadbackRequest.done](Rendering.AsyncGPUReadbackRequest-done.md) on any request after this call, it always returns `true` whether the request completed successfully or not.
You can use [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) to find out whether a request has been successful or not.
WaitAllRequests stalls both the GPU and the CPU. This means that calling this function results in a large performance decrease. Therefore, you should use this function sparingly.
