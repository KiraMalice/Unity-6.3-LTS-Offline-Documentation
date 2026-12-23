---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneUtility.GetBuildIndexByScenePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneUtility.GetBuildIndexByScenePath.html"
source_sha256: 4243ecccdd54290570fe4225eaf334b85726406916e53bcbf37cdcab113011bd
---

# [SceneUtility](SceneManagement.SceneUtility.md).GetBuildIndexByScenePath

## Declaration

```csharp
public static int GetBuildIndexByScenePath(string scenePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scenePath | Scene path (e.g: "Assets/Scenes/Scene1.unity"). |

### Returns

**int**
Build index.

### Description

Get the build index from a Scene path.

The build index refers to the index into the list of Scenes as specified in the Build Settings window.  
  
If the scene isn't found it returns -1.
