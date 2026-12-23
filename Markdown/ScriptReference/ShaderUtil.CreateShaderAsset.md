---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.CreateShaderAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.CreateShaderAsset.html"
source_sha256: 93bcf6e40ecebd62e09140368baa412d494fca13ec16706d092387f382ba715f
---

# [ShaderUtil](ShaderUtil.md).CreateShaderAsset

## Declaration

```csharp
public static Shader CreateShaderAsset(AssetImporters.AssetImportContext context,
string source,
bool compileInitialShaderVariants);
```

## Declaration

```csharp
public static Shader CreateShaderAsset(string source,
bool compileInitialShaderVariants);
```

## Declaration

```csharp
public static Shader CreateShaderAsset(string source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | A context object that the asset system needs to register shader dependencies properly. |
| source | A string that contains a shader written in [ShaderLab](../Manual/SL-Shader.md) code. |
| compileInitialShaderVariants | Set to true to compile the [ShaderLab](../Manual/SL-Shader.md) code contained in the source string; otherwise false. |

### Description

Creates a new [Shader](Shader.md) object from the provided source code string. You can use this method alongside the [ScriptedImporter](AssetImporters.ScriptedImporter.md) to create custom shader generation tools in the Editor.
