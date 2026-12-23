---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.IsPreviewSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.IsPreviewSupported.html"
source_sha256: 38c520bd6e1ebb874cb1ff3f789a81af27f3c51aec0f2b6395aeb0efcad45484
---

# [RenderPipeline](Rendering.RenderPipeline.md).IsPreviewSupported

## Declaration

```csharp
protected bool IsPreviewSupported(Camera camera,
out string reason);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera to check if it is compatible with preview. |
| reason | The reason why it is not compatible. This message will be displayed instead of the preview in the Preview widget in the scene. |

### Returns

**bool**
If false, the preview is forbidden for this camera.

### Description

Allow to specify if a camera can be previewed or not.

Preview are done with the SceneView's preview widget. When selecting a camera to preview, this method will be called to determine if the camera is previewable or not.
The default implementation of this method consider every camera is previewable, but it may not be the case for the custom RenderPipeline you write on your own. If it is the case, override this method.
