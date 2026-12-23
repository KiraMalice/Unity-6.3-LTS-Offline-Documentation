---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shaders.ShaderBuildSettings.KeywordDeclarationOverride-keywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shaders.ShaderBuildSettings.KeywordDeclarationOverride-keywords.html"
source_sha256: 6769e9d19115d3d33e1679658b6c37c4400afc11b3eed0b0900346e7041cfdf8
---

# [ShaderBuildSettings.KeywordDeclarationOverride](Shaders.ShaderBuildSettings.KeywordDeclarationOverride.md).keywords

## Declaration

```csharp
public KeywordOverrideInfo[] keywords;
```

### Description

An array of keywords defining the target of this override.

Any shader containing a keyword declaration with the exact keywords defined here will be affected by the override. The array data also defines which keywords are still kept in the build when the override is being applied.
