---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shaders.ShaderBuildSettings.KeywordDeclarationOverrides.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shaders.ShaderBuildSettings.KeywordDeclarationOverrides.html"
source_sha256: e9289295b677d588751d0af91f1ffecbc36978d80cd5285ef40d0bd4cf2c94d7
---

# [ShaderBuildSettings](Shaders.ShaderBuildSettings.md).KeywordDeclarationOverrides

## Declaration

```csharp
public KeywordDeclarationOverride[] KeywordDeclarationOverrides;
```

### Description

An array of all the keyword declaration overrides in this settings configuration.

Setting the value of this property will run validation on the data and throw an `ArgumentException` in the case of invalid data. This property can only be used for setting the override data. To read the current data the [ShaderBuildSettings.GetKeywordDeclarationOverridesCopy](Shaders.ShaderBuildSettings.GetKeywordDeclarationOverridesCopy.md) method must be used.
