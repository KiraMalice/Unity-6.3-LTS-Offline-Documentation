---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadbackRequest.GetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadbackRequest.GetData.html"
source_sha256: 1aa90c0a02a2dc144ac26284837b0795fe81db24cddbca2bcfee92099103d628
---

# [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md).GetData

## Declaration

```csharp
public NativeArray<T> GetData(int layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer | The index of the layer to retrieve. |

### Description

Fetches the data of a successful request.

This method throws an InvalidOperationException if called when the request has not been fulfilled or has been disposed of.
If the request is still pending then calling [AsyncGPUReadbackRequest.done](Rendering.AsyncGPUReadbackRequest-done.md) on this request will return false.
In the case of a request not completing successfully, or if it has been disposed of then calling [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) on this request will return true.
Layer index allows you to access the different request slices of a [Texture3D](Texture3D.md),TextureCube,[Texture2DArray](Texture2DArray.md) and TextureCubeArray.
