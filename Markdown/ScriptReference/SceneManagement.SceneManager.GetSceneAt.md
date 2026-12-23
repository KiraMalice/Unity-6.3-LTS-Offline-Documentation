---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.GetSceneAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.GetSceneAt.html"
source_sha256: 00cb074fa9071ce8cd2a9ce76ad4747fdfb3b0a36c9689ec0e651782b32f2bff
---

# [SceneManager](SceneManagement.SceneManager.md).GetSceneAt

## Declaration

```csharp
public static SceneManagement.Scene GetSceneAt(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the scene to get. Index must be greater than or equal to 0 and less than [SceneManager.sceneCount](SceneManagement.SceneManager-sceneCount.md). |

### Returns

**Scene**
A reference to the Scene at the index specified.

### Description

Gets the scene at the specified index in the SceneManager's scene list. This includes scenes that are currently loading or unloading.

Additional resources: [SceneManager.loadedSceneCount](SceneManagement.SceneManager-loadedSceneCount.md), [SceneManager.sceneCount](SceneManagement.SceneManager-sceneCount.md).

```csharp
using System.Text;
using UnityEditor;
using UnityEngine.SceneManagement;

public class Example
{
    // adds a menu item which gives a brief summary of currently open Scenes
    [MenuItem("SceneExample/Scene Summary")]
    public static void ListSceneNames()
    {
        StringBuilder sb;

        if (SceneManager.sceneCount > 0)
        {
            sb = new StringBuilder();
            for (int n = 0; n < SceneManager.sceneCount; ++n)
            {
                Scene scene = SceneManager.GetSceneAt(n);
                sb.Append(scene.name);
                sb.Append(scene.isLoaded ? " (Loaded, " : " (Not Loaded, ");
                sb.Append(scene.isDirty ? "Dirty, " : "Clean, ");
                sb.Append(scene.buildIndex >= 0 ? " in build)\n" : " NOT in build)\n");
            }
        }
        else
        {
            sb = new StringBuilder("No open Scenes.");
        }
        EditorUtility.DisplayDialog("Scene Summary", sb.ToString(), "OK");
    }
}
```
