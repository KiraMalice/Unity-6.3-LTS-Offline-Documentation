---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-currentScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-currentScene.html"
source_sha256: 851debdd79542fd2cb45c0c3d2f164d0954651805539da5df3192a541a6fa9d7
---

**Method group is Obsolete**

# [EditorApplication](EditorApplication.md).currentScene

## Declaration

```csharp
Obsolete 

public static string currentScene;
```

### Description

The path of the Scene that the user has currently open (Will be an empty string if no Scene is currently open). (Read Only)

All paths are relative to the project folder. Like: "Assets/MyScenes/MyScene.unity".

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    // saves the current Scene into a new temporary scene.
    [MenuItem("Example/Save temp Scene %s")]
    static void SaveTempScene()
    {
        string[] path = EditorApplication.currentScene.Split(char.Parse("/"));
        path[path.Length - 1] = "Temp_" + path[path.Length - 1];
        EditorApplication.SaveScene(string.Join("/", path));
    }
}
```
