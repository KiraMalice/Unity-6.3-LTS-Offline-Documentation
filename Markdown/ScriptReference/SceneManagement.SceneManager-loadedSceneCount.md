---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager-loadedSceneCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager-loadedSceneCount.html"
source_sha256: 19a90f847cc6fdf5fb60b7ece8ac1f626c0e06b8d1aba11efa8660479505cc3a
---

# [SceneManager](SceneManagement.SceneManager.md).loadedSceneCount

## Declaration

```csharp
public static int loadedSceneCount;
```

### Description

The number of loaded Scenes.

Returns the current number of loaded Scenes. This doesn't include the Scenes that are currently loading or unloading. For the total number of Scenes see [SceneManager.sceneCount](SceneManagement.SceneManager-sceneCount.md).

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEditor;

public class Example
{
    // adds a custom menu item which displays the number of open Scenes in a Dialogue Box
    [MenuItem("SceneExample/Number Of Scenes")]
    public static void NumberOfScenes()
    {
        EditorUtility.DisplayDialog("Number of loaded Scenes:", SceneManager.loadedSceneCount.ToString(), "OK");
    }
}
```
