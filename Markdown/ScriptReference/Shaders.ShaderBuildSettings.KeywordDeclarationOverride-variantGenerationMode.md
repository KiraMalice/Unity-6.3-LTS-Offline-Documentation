---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shaders.ShaderBuildSettings.KeywordDeclarationOverride-variantGenerationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shaders.ShaderBuildSettings.KeywordDeclarationOverride-variantGenerationMode.html"
source_sha256: c5f0656b741f8c23e064a1b03afe9b6aefa339c3c4509d3bf8d81ea7e91c7ac0
---

# [ShaderBuildSettings.KeywordDeclarationOverride](Shaders.ShaderBuildSettings.KeywordDeclarationOverride.md).variantGenerationMode

## Declaration

```csharp
public Shaders.ShaderBuildSettings.ShaderVariantGenerationMode variantGenerationMode;
```

### Description

The variant generation mode override.

This effectively determines the keyword type of the specified keyword declaration. It can either keep the original type declared in each individual shader or force the type to `multi_compile`, `shader_feature` or `dynamic_branch`.
