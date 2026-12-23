---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.CreateRayTracingShaderAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.CreateRayTracingShaderAsset.html"
source_sha256: d85674db44d3627d2d3abc3439ec28c1ab8dfa40aeec5efca2453c4368ab0d91
---

# [ShaderUtil](ShaderUtil.md).CreateRayTracingShaderAsset

## Declaration

```csharp
public static Rendering.RayTracingShader CreateRayTracingShaderAsset(AssetImporters.AssetImportContext context,
string source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context object the asset system uses to register shader dependencies. |
| source | The string that contains a shader written in HLSL code. |

### Description

Creates a new [RayTracingShader](Rendering.RayTracingShader.md) object from the provided source code string. You can use this method alongside the [ScriptedImporter](AssetImporters.ScriptedImporter.md) to create custom ray tracing shader generation tools in the Editor.
