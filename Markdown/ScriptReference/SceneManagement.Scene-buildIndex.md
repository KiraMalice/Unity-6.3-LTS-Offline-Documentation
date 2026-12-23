---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Scene-buildIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Scene-buildIndex.html"
source_sha256: 42f49663fbda3988e7577238e48b9142c6121f4b4f9b411b6e3b908dd56495a6
---

# [Scene](SceneManagement.Scene.md).buildIndex

## Declaration

```csharp
public int buildIndex;
```

### Description

Return the index of the Scene in the Build Settings.

[Scene.buildIndex](SceneManagement.Scene-buildIndex.md) varies from zero to the number of [Scene](SceneManagement.Scene.md)s in the `Build Settings` minus one. This is because indexes start at zero, so the first [Scene](SceneManagement.Scene.md) is at position zero in the [buildIndex](SceneManagement.Scene-buildIndex.md). For example, five [Scene](SceneManagement.Scene.md)s in the `Build Settings` have an index from zero to four.  
  
Unity ignores any numbers in a `Scene` name. For example, if you add a `Scene` called `scene15` to a list of five [Scene](SceneManagement.Scene.md)s in the `Build Settings`, Unity gives it a [buildIndex](SceneManagement.Scene-buildIndex.md) of 5.  
  
A `Scene` that is not added to the `Scenes in Build` window returns a [buildIndex](SceneManagement.Scene-buildIndex.md) one more than the highest in the list. For example, if you don’t add a `Scene` to a `Scenes in Build` window that already has 6 Scenes in it, then [Scene.buildIndex](SceneManagement.Scene-buildIndex.md) returns 6 as its index .  
  
If the `Scene` is loaded through an `AssetBundle`, [Scene.buildIndex](SceneManagement.Scene-buildIndex.md) returns -1.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

// Show the buildIndex for the current script.
//
// The Build Settings window shows 5 added Scenes.  These have buildIndex values from
// 0 to 4. Each Scene has a version of this script applied.
//
// In the Project, create 5 Scenes called scene1, scene2, scene3, scene4 and scene5.
// In each Scene add an empty GameObject and attach this script to it.
//
// Each Scene randomly switches to a different Scene when the button is clicked.

public class ExampleScript : MonoBehaviour
{
    Scene scene;

    void Start()
    {
        scene = SceneManager.GetActiveScene();
        Debug.Log("Active Scene name is: " + scene.name + "\nActive Scene index: " + scene.buildIndex);
    }

    void OnGUI()
    {
        GUI.skin.button.fontSize = 20;

        if (GUI.Button(new Rect(10, 80, 180, 60), "Change from scene " + scene.buildIndex))
        {
            int nextSceneIndex = Random.Range(0, 4);
            SceneManager.LoadScene(nextSceneIndex, LoadSceneMode.Single);
        }
    }
}
```
