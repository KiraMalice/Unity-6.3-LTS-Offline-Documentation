---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorCameraUtils.GetRenderersFilteringResults.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorCameraUtils.GetRenderersFilteringResults.html"
source_sha256: 30eb5b8f48b84c156933be510918cffcdf99015e8440050f8bc52efba8e3753b
---

# [EditorCameraUtils](Rendering.EditorCameraUtils.md).GetRenderersFilteringResults

## Declaration

```csharp
Obsolete 


public static void GetRenderersFilteringResults(ReadOnlySpan<int> rendererIDs,
Span<bool> results);
```

## Declaration

```csharp
public static void GetRenderersFilteringResults(ReadOnlySpan<EntityId> rendererIDs,
Span<bool> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rendererIDs | Span containing Renderers' instance IDs. |
| results | Output Span. If an element is `true`, it indicates that the Renderer element of the input aray should be rendered under the current SceneView scene filtering settings. |

### Description

Returns the SceneView scene filtering results for a specified NativeArray of Renderer instance IDs.

This function retrieves the [SceneView](SceneView.md) scene filtering results for a group of [Renderer](Renderer.md)s.
