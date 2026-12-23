---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineEditorUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineEditorUtility.html"
source_sha256: 51469c246e7a1e78b335ed6a0256e4103fee2ef6f824d9bb6a09117aa8c35060
---

# RenderPipelineEditorUtility

class in
UnityEditor.Rendering

## Declaration

```csharp

```

### Description

Helper class that contains a utility function on ScriptableRenderPipeline for Editor.

### Static Properties

| Property | Description |
| --- | --- |
| [onRenderingLayerCountChanged](Rendering.RenderPipelineEditorUtility-onRenderingLayerCountChanged.md) | An event triggered when the count of defined rendering layers changes. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetDerivedTypesSupportedOnCurrentPipeline](Rendering.RenderPipelineEditorUtility.GetDerivedTypesSupportedOnCurrentPipeline.md) | Returns the types that're children of T and have a SupportedOnRenderPipelineAttribute corresponding to the render pipeline you're using. Order of the return types is arbitrary. |
| [GetPipelineTypeFromPipelineAssetType](Rendering.RenderPipelineEditorUtility.GetPipelineTypeFromPipelineAssetType.md) | Given a RenderPipelineAsset type, returns the corresponding RenderPipeline type. |
| [TryAddRenderingLayerName](Rendering.RenderPipelineEditorUtility.TryAddRenderingLayerName.md) | Add a new Layer to Rendering Layers in the Tags and Layers manager. |
| [TryRemoveLastRenderingLayerName](Rendering.RenderPipelineEditorUtility.TryRemoveLastRenderingLayerName.md) | Remove a last Layer to Rendering Layers in the Tags and Layers manager. The default Rendering Layer cannot be removed. |
| [TrySetRenderingLayerName](Rendering.RenderPipelineEditorUtility.TrySetRenderingLayerName.md) | Give a possibility to change a Rendering Layer name. |
