---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-pipelineType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-pipelineType.html"
source_sha256: c7c9c19619d60b815f0c87804d68b39cddf5d9bfa749a0d4fcfe38dd6ca2d7b1
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).pipelineType

## Declaration

```csharp
public Type pipelineType;
```

### Description

Returns a [RenderPipeline](Rendering.RenderPipeline.md) type associated with the given [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) instance.

The result is based on the generic parameter type of [RenderPipelineAsset<T0>](Rendering.RenderPipelineAsset_1.md). If a custom Render Pipeline Asset does not inherit from the [RenderPipelineAsset<T0>](Rendering.RenderPipelineAsset_1.md) generic class, this method returns null by default.
