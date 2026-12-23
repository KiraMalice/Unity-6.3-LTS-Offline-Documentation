---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.CreateComputeShaderAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.CreateComputeShaderAsset.html"
source_sha256: 67d84c29f632ed1e761682836d662f498c1e93e7a07bdf32887e2607163dad51
---

# [ShaderUtil](ShaderUtil.md).CreateComputeShaderAsset

## Declaration

```csharp
public static ComputeShader CreateComputeShaderAsset(AssetImporters.AssetImportContext context,
string source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context object the asset system uses to register shader dependencies. |
| source | The string that contains a shader written in HLSL code. |

### Description

Creates a new [ComputeShader](ComputeShader.md) object from the provided source code string. You can use this method alongside the [ScriptedImporter](AssetImporters.ScriptedImporter.md) to create custom compute shader generation tools in the Editor.
