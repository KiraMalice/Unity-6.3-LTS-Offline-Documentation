---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.ExecuteMenuItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.ExecuteMenuItem.html"
source_sha256: 771db193601ec6472548925ba5e69517a071a319dbb33c2143d202b0c986cc81
---

# [EditorApplication](EditorApplication.md).ExecuteMenuItem

## Declaration

```csharp
public static bool ExecuteMenuItem(string menuItemPath);
```

### Description

Invokes the menu item in the specified path.

This function also works with Editor Scripts.

```csharp
// Simple script that lets you create a new
// Scene, create a cube and an empty game object in the Scene
// Save the Scene and close the editor

using UnityEditor;
using UnityEditor.SceneManagement;

public class ExampleClass
{
    [MenuItem("Examples/Execute menu items")]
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
