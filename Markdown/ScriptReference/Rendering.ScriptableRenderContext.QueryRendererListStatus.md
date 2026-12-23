---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.QueryRendererListStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.QueryRendererListStatus.html"
source_sha256: 7c443c26dc50596512f9d7d5b428d862a10c34ec3c1cea1d997c5456d1fb4058
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).QueryRendererListStatus

## Declaration

```csharp
public Rendering.RendererListStatus QueryRendererListStatus(Rendering.RendererList rendererList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rendererList | The RendererList to query. |

### Returns

**RendererListStatus**
Returns the status of the RendererList.

### Description

Queries the status of a [RendererList](Rendering.RendererList.md).

You can use this command to expose information about the visible GameObjects before recording any rendering commands in a command buffer. For example, by querying the status of a RendererList that includes only transparent GameObjects, the application can know if any transparent GameObjects are visible in the current view and, if not, skip the setup of any rendering passes required to draw them.  
  
Before querying a RendererList for its status, the application should first call [ScriptableRenderContext.PrepareRendererListsAsync](Rendering.ScriptableRenderContext.PrepareRendererListsAsync.md).
