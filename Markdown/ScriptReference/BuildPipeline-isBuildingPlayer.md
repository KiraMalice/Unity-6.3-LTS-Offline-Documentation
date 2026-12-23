---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline-isBuildingPlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline-isBuildingPlayer.html"
source_sha256: 9ad56f12ff07c4bed72d06db327a2de95ae0aa3dcc78f168b9cc8e6610c803e7
---

# [BuildPipeline](BuildPipeline.md).isBuildingPlayer

## Declaration

```csharp
public static bool isBuildingPlayer;
```

### Description

Returns true when Unity is actively building a Player or AssetBundles

This returns true during Player builds ([BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md)) and AssetBundle builds ([BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md)).
It can be used to check the context inside script code that could be triggered during a build, for example when [ExecuteAlways](ExecuteAlways.md) is being used on a [MonoBehaviour](MonoBehaviour.md).
