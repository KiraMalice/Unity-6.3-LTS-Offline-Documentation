---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.GetAllScenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.GetAllScenes.html"
source_sha256: c9aa621d11a6073212aceb2310506a12219f3cacc9f8b0d0087cafc5e93a109d
---

**Method group is Obsolete**

# [SceneManager](SceneManagement.SceneManager.md).GetAllScenes

## Declaration

```csharp
Obsolete 


public static Scene[] GetAllScenes();
```

### Returns

**Scene[]**
Array of Scenes in the Hierarchy.

### Description

Returns an array of all the Scenes currently open in the hierarchy.

This list will contain all the Scenes currently open in the hierarchy. This is not necessarily the same as all the Scenes that exist in your project, or that are listed in the [Build Settings](../Manual/BuildSettings.md).

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Scene[] scenes = SceneManager.GetAllScenes();

        foreach (Scene sc in scenes)
            Debug.Log("'" + sc.name + "'");
    }
}
```

This API is obsolete. Please use [SceneManager.sceneCount](SceneManagement.SceneManager-sceneCount.md) and SceneManager.GetSceneAt() instead.
