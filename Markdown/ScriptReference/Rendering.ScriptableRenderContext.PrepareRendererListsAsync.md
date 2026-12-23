---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.PrepareRendererListsAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.PrepareRendererListsAsync.html"
source_sha256: bd03e9ba174df379a2bb391047bb89761cc37e6ba7e5d7af15af81b2b349b6f4
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).PrepareRendererListsAsync

## Declaration

```csharp
public void PrepareRendererListsAsync(List<RendererList> rendererLists);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rendererLists | The list of RendererList objects to prepare for rendering. |

### Description

Starts to process the provided RendererLists in the background.

With this command, an application can manually start the batch processing and filtering of the visible GameObjects. It is an asynchronous operation and the control returns immediately to the application. To check the status for each RendererList, use ScriptableRenderContext.QueryRendererList.  
  
If you do not use this command, then the batch processing of RendererLists begins with [ScriptableRenderContext.Submit](Rendering.ScriptableRenderContext.Submit.md). By using this command, the application can start the processing of a number of RendererLists manually at the beginning of a frame, before recording any other rendering commands. This enables RendererList processing to overlap with other work, which improves performance.  
  
Furthermore, by using the [ScriptableRenderContext.QueryRendererListStatus](Rendering.ScriptableRenderContext.QueryRendererListStatus.md) command, the application can get information about the type of visible objects in the scene and optimize rendering accordingly (for example by skipping a color pyramid generation pass if no objects with distortion are visible).
