---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-prefixedRenderingLayerMaskNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-prefixedRenderingLayerMaskNames.html"
source_sha256: 799bd5d588fe572170b4cdfe10552a10156551a0dc8ca7fcf2f5e48196fca645
---

**Method group is Obsolete**

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).prefixedRenderingLayerMaskNames

## Declaration

```csharp
Obsolete 

public string[] prefixedRenderingLayerMaskNames;
```

### Returns

**string[]**
Returns the mask names defined in [renderingLayerMaskNames](Rendering.RenderPipelineAsset-renderingLayerMaskNames.md), but with each name prefixed by its index in the array, a colon, and a space. For example, if the element with an index of 2 has the name "Example Name", its value in this array is "2: Example Name".

### Description

Returns the names of the Rendering Layer Masks for this pipeline, with each name prefixed by a unique numerical ID.

This property is useful for creating custom Editor UI for a render pipeline. If the array of Rendering Layer Mask names contains duplicate names, this property lets you distinguish them by their prefix.
