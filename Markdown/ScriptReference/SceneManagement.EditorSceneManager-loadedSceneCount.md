---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager-loadedSceneCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager-loadedSceneCount.html"
source_sha256: 943bccd3eeb26826e6cba34cc55d56abbb0c937e4271af8bb0b69ceb45ba136b
---

**Method group is Obsolete**

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).loadedSceneCount

## Declaration

```csharp
Obsolete 

public static int loadedSceneCount;
```

### Description

The number of loaded Scenes.

Returns the current number of loaded Scenes in the Editor. The difference between loadedSceneCount and [SceneManager.sceneCount](SceneManagement.SceneManager-sceneCount.md) is for scenes that are shown in the Hierarchy but are unloaded. [SceneManager.sceneCount](SceneManagement.SceneManager-sceneCount.md) counts those scenes, but loadedSceneCount does not.

```csharp
using UnityEditor;
using UnityEditor.SceneManagement;

public class Example
{
    // adds a custom menu item which displays the number of open Scenes in a Dialogue Box
    [MenuItem("SceneExample/Number Of Scenes")]
    public static void NumberOfScenes()
    {
        EditorUtility.DisplayDialog("Number of loaded Scenes:", EditorSceneManager.loadedSceneCount.ToString(), "OK");
    }
}
```
