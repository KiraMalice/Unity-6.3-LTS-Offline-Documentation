---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.GetPlayerAssetRepresentations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.GetPlayerAssetRepresentations.html"
source_sha256: 36737d05a2c3781b270da39fad80055426f0232eb8ab102dfeb5f6650bf6e994
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).GetPlayerAssetRepresentations

## Declaration

```csharp
public static ObjectIdentifier[] GetPlayerAssetRepresentations(GUID asset,
BuildTarget target);
```

### Description

Returns a list of visible objects directly contained inside of an asset.

The returned objects are not loaded, and thus this method is more performant than [AssetDatabase.LoadAllAssetRepresentationsAtPath](AssetDatabase.LoadAllAssetRepresentationsAtPath.md).
