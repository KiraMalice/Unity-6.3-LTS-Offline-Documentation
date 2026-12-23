---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.UpdateShaderAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.UpdateShaderAsset.html"
source_sha256: 41962abed7f36b79b48cc36c2bccf191233d90dfc74d5f2a315679aacce5f190
---

# [ShaderUtil](ShaderUtil.md).UpdateShaderAsset

## Declaration

```csharp
public static void UpdateShaderAsset(AssetImporters.AssetImportContext context,
Shader shader,
string source,
bool compileInitialShaderVariants);
```

## Declaration

```csharp
public static void UpdateShaderAsset(Shader shader,
string source,
bool compileInitialShaderVariants);
```

## Declaration

```csharp
public static void UpdateShaderAsset(Shader shader,
string source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | A context object that the asset system needs to register shader dependencies properly. |
| source | A string that contains a shader written in [ShaderLab](../Manual/SL-Shader.md) code. |
| compileInitialShaderVariants | Set to true to compile the [ShaderLab](../Manual/SL-Shader.md) code contained in the source string; otherwise false. |
| shader | The [Shader](Shader.md) to update. |

### Description

Replaces the existing source code in the specified shader with the source code in the supplied string.
