---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.PackedAssets-shortPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.PackedAssets-shortPath.html"
source_sha256: 543ada520d38e67a81ecf0942fa770543be52714280891eb1194c6c0d3ee783f
---

# [PackedAssets](Build.Reporting.PackedAssets.md).shortPath

## Declaration

```csharp
public string shortPath;
```

### Description

The file name

For player builds this the filename relative to the Data folder of the build, for example "globalgamemanagers.assets.resS".  
  
For an AssetBundle this is the filename inside the Unity Archive file, for example "CAB-cc6c60ef8808e0fc6663136604321554" and "CAB-cc6c60ef8808e0fc6663136604321554.resS".  
  
Additional resources: [BuildFile](Build.Reporting.BuildFile.md)
