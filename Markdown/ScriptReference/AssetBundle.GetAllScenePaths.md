---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.GetAllScenePaths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.GetAllScenePaths.html"
source_sha256: 3774a32eddf55db12fdd42308a096edd3a2d961e072cb1f4e1a35b930ce16bc3
---

# [AssetBundle](AssetBundle.md).GetAllScenePaths

## Declaration

```csharp
public string[] GetAllScenePaths();
```

### Description

Return all the names of Scenes in the AssetBundle.

The names are the project-relative path of each .unity file, unless a different name was specified at build time.  
  
 An AssetBundle can store either Scenes or Assets, never a mix of the two. If the AssetBundle contains only Assets this returns an empty string array.  
  
 Additional resources: [AssetBundle.isStreamedSceneAssetBundle](AssetBundle-isStreamedSceneAssetBundle.md), [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md), [AssetBundleBuild.addressableNames](AssetBundleBuild-addressableNames.md)
