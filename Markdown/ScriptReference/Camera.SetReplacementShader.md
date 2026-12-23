---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.SetReplacementShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.SetReplacementShader.html"
source_sha256: 8dc41107e64a5c3c6f912f7eea3587cae2891b83f7f4bea525b0cdc2d973d3f7
---

# [Camera](Camera.md).SetReplacementShader

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void SetReplacementShader(Shader shader,
string replacementTag);
```

### Description

Make the camera render with shader replacement.

See [Rendering with Replaced Shaders](../Manual/SL-ShaderReplacement.md) page for details.  
  
If the replacementTag argument is not in use, pass an empty string as the value.  
  
After calling this function, camera will render its view with shader replacement. Call
[ResetReplacementShader](Camera.ResetReplacementShader.md) to reset it back to normal rendering.  
  
Additional resources: [Rendering with Replaced Shaders](../Manual/SL-ShaderReplacement.md), [ResetReplacementShader](Camera.ResetReplacementShader.md), [RenderWithShader](Camera.RenderWithShader.md).
