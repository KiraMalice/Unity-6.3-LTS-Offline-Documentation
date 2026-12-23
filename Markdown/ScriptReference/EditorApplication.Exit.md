---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.Exit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.Exit.html"
source_sha256: 4f38aee276c33fb82af0d910c822a2b851c60b434c45837b918dc4e32a45960e
---

# [EditorApplication](EditorApplication.md).Exit

## Declaration

```csharp
public static void Exit(int returnValue);
```

### Description

Exit the Unity editor application.

Calling this function will exit right away, without asking to save changes, so you may lose data!
This function is mostly useful for exiting out of a commandline process with a specific error.  
  
  
Additional resources: [Unity command line arguments](../Manual/CommandLineArguments.md).

```csharp
// Simple script that lets you create a new
// Scene, create a cube and an empty game object in the Scene
// Save the Scene and close the editor

using UnityEditor;
using UnityEditor.SceneManagement;

public class ExampleClass
{
    [MenuItem("Examples/Chain Actions and close")]
    static void EditorPlaying()
    {
        var newScene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

        EditorApplication.ExecuteMenuItem("GameObject/3D Object/Cube");
        EditorApplication.ExecuteMenuItem("GameObject/Create Empty");

        EditorSceneManager.SaveScene(newScene, "Assets/MyNewScene.unity");
        EditorApplication.Exit(0);
    }
}
```
