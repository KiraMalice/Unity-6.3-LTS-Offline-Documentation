---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.SetLoadingMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.SetLoadingMaterial.html"
source_sha256: eba8484be6bced09b98b07e118e9411b790d53c71416c1fa39a648d3a193cc7a
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).SetLoadingMaterial

## Declaration

```csharp
public void SetLoadingMaterial(Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | The material to display while a shader is compiling. If this value is `null`, Unity does not display anything. |

### Description

Set the loading material for the `BatchRendererGroup`.

When you render with a `BatchRendererGroup` and a shader is currently compiling, Unity doesn't display the default [loading shader](../Manual/shader-error.md). Use this function to display a given material instead.
