---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RecreatePipelineOnChangeAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RecreatePipelineOnChangeAttribute.html"
source_sha256: bf189f32c7f87d88f24c6b68da414d16c2fc543ff91d2b12699bec7ef1e8b309
---

# RecreatePipelineOnChangeAttribute

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This attribute is used on field of a [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) to ensure pipeline would be recreated if the value is changed.

If the settings change through the default inspector or through the Reset or through SetValueAndNotify, RenderPipelineEditorUtility.RecreateRenderPipelineMatchingSettings is called onto the settings.
