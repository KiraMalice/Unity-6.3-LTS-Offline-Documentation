---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-rawRenderQueue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-rawRenderQueue.html"
source_sha256: 9ba9abb042ece27d731603ab0e0e4f2f7199c4ea28f6ae698429d60f756dcfb5
---

# [Material](Material.md).rawRenderQueue

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public int rawRenderQueue;
```

### Description

Raw render queue of this material.

This property returns the render queue override value of this material. The value returned is -1 if no override has been specified (i.e. the actual renderQueue value used for rendering will be [Shader.renderQueue](Shader-renderQueue.md)), or a custom value in [0..5000] range if set.  
  
For purposes of getting the actual render queue value used for rendering, refer to [Material.renderQueue](Material-renderQueue.md).  
  
Additional resources: [Material.renderQueue](Material-renderQueue.md), [Shader.renderQueue](Shader-renderQueue.md), [RenderQueue](Rendering.RenderQueue.md) enum, [subshader tags](../Manual/SL-SubShaderTags.md).
