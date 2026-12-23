---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.SetErrorMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.SetErrorMaterial.html"
source_sha256: 0833b245150f71fd5777dfbf662ac173fdfdfd11772fa7f6d6d2a602a298bdad
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).SetErrorMaterial

## Declaration

```csharp
public void SetErrorMaterial(Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | The material to display when there is a problem with a shader or material. If this value is `null`, Unity does not display anything. |

### Description

Set the error material for the `BatchRendererGroup`. This material will be used internally by Unity to render the draw commands referring to erroneous shaders. You can also pass 'null' to this method to unset the material.

When you render with a `BatchRendererGroup` and there is a problem with the shader or material, Unity doesn't display the default [error shader](../Manual/shader-error.md). Use this function to display a given material instead.
\*\*Note:\*\* For performance reasons, Unity only displays this material in the Editor and in development builds. Unity does not display this material in release builds.
