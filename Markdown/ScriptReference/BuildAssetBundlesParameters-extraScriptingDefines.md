---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundlesParameters-extraScriptingDefines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundlesParameters-extraScriptingDefines.html"
source_sha256: bee9ebc0c224b251c2f7f32ab2bfd3b391960215b8bbe01ca80eeb2bf1646efe
---

# [BuildAssetBundlesParameters](BuildAssetBundlesParameters.md).extraScriptingDefines

## Declaration

```csharp
public string[] extraScriptingDefines;
```

### Description

User-specified preprocessor defines used while compiling assemblies during the AssetBundle build. (optional)

Preprocessor defines may be used to exclude serialized fields from class definitions, so this can be have an influence on how objects are serialized during the build process.
Typically value passed here should match any extra scripting defines passed during the player build.   
   
Additional resources: [BuildPlayerOptions.extraScriptingDefines](BuildPlayerOptions-extraScriptingDefines.md)
