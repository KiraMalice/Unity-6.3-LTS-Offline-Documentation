---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shaders.ShaderBuildSettings.ValidateKeywordDeclarationOverrides.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shaders.ShaderBuildSettings.ValidateKeywordDeclarationOverrides.html"
source_sha256: c2a56fd215e120543d51cddcd3bf8bdf1a8a727ad76847fe5483045b4b907d55
---

# [ShaderBuildSettings](Shaders.ShaderBuildSettings.md).ValidateKeywordDeclarationOverrides

## Declaration

```csharp
public static bool ValidateKeywordDeclarationOverrides(KeywordDeclarationOverride[] overrides,
out string msg);
```

### Parameters

| Parameter | Description |
| --- | --- |
| overrides | The keyword declaration override array to validate. |
| msg | The error message if validation errors occur. |

### Returns

**bool**
True if the keyword declaration override data is valid.

### Description

Validates the keyword declaration override data.

This method checks that the override array does not contain multiple entries with the same keyword set. It also runs data validation on each element individually.
