---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundlesParameters-targetPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundlesParameters-targetPlatform.html"
source_sha256: ea0b7d5234506116389059a99280bc663008a7564a00cc6bdced3802860e9967
---

# [BuildAssetBundlesParameters](BuildAssetBundlesParameters.md).targetPlatform

## Declaration

```csharp
public BuildTarget targetPlatform;
```

### Description

The [BuildTarget](BuildTarget.md) to build. (optional)

An AssetBundle is only compatible with the specific platform that it was built for, so you must produce different builds of a given bundle to use
the assets on different platforms.  
  
 If targetPlatform is not specified, e.g. it is 0, then the targetPlatform and subtarget fields will all be determined from the current build settings.   
   
Additional resources: [EditorUserBuildSettings.activeBuildTarget](EditorUserBuildSettings-activeBuildTarget.md).
