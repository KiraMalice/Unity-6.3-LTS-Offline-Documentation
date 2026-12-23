---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadbackRequest-forcePlayerLoopUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadbackRequest-forcePlayerLoopUpdate.html"
source_sha256: f5e5e1c3b89b981ef3e14e42209e5f893287a448da445e7b23c35760fcf33cef
---

# [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md).forcePlayerLoopUpdate

## Declaration

```csharp
public bool forcePlayerLoopUpdate;
```

### Description

In the Editor, defines whether the Player loop is updated while the GPU request is in flight.

Defaults value: true.
If true, forces the Player loop to be updated until the GPU request is fulfilled. This guarantees that the request is completed as fast as possible, but if a new [AsyncGPUReadback.Request](Rendering.AsyncGPUReadback.Request.md) is issued every frame, the Editor will never go into the idle state.
If false, the Player loop is not forced to update, so the Editor is able to enter the idle state immediately after this request. The request might not finish until the Editor wakes up again, for example, when the Scene view camera is moved or an inspector property changes.
