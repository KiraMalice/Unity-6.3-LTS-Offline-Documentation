---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineEditorUtility-onRenderingLayerCountChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineEditorUtility-onRenderingLayerCountChanged.html"
source_sha256: 5d1338e4fda8b5192da2e9dfa7d554dd3813ab540e85cc9172920906aa643e67
---

# [RenderPipelineEditorUtility](Rendering.RenderPipelineEditorUtility.md).onRenderingLayerCountChanged

## Declaration

```csharp
public static Unity.Android.Gradle.Manifest.Action onRenderingLayerCountChanged;
```

### Description

An event triggered when the count of defined rendering layers changes.

This can occur when rendering layers are added or removed in [Tags and Layers manager](../Manual/class-TagManager.md). Ensure your event handlers are unsubscribed when no longer needed.
