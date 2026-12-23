---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.GetSceneByName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.GetSceneByName.html"
source_sha256: 1aed342c07f714aa7617e401bb242b16dc880047ae42d14d14dd8fa249a1a0b7
---

# [SceneManager](SceneManagement.SceneManager.md).GetSceneByName

## Declaration

```csharp
public static SceneManagement.Scene GetSceneByName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of Scene to find. |

### Returns

**Scene**
A reference to the Scene, if valid. If not, an invalid Scene is returned.

### Description

Searches through the Scenes loaded for a Scene with the given name.

The name has to be without the .unity extension. The name can be the last part of the name as displayed in the BuildSettings window in which case the first Scene that matches will be returned. The name can also be the path as displayed in the Build Settings (still without the .unity extension), in which case only the exact match will be returned. This is case insensitive.
