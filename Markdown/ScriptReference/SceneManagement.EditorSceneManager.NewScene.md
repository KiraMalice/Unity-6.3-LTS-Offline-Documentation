---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.NewScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.NewScene.html"
source_sha256: a4d1c6001e420f2958a400f56c0e9b14d09aaff2ac77e5316a33adc7c67aa1f0
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).NewScene

## Declaration

```csharp
public static SceneManagement.Scene NewScene(SceneManagement.NewSceneSetup setup,
SceneManagement.NewSceneMode mode = NewSceneMode.Single);
```

### Parameters

| Parameter | Description |
| --- | --- |
| setup | Whether the new Scene should use the default set of GameObjects. |
| mode | Whether to keep existing Scenes open. |

### Returns

**Scene**
A reference to the new Scene.

### Description

Create a new Scene.

The setup parameter allows you to select whether or not the default set of GameObjects should be added to the new Scene. See [NewSceneSetup](SceneManagement.NewSceneSetup.md) for more information about the options.  
  
The mode parameter allows you to select how to open the new Scene, and whether to keep existing Scenes in the Hierarchy. See [NewSceneMode](SceneManagement.NewSceneMode.md) for more information about the options.

```csharp
using UnityEditor;
using UnityEditor.SceneManagement;

public class ExampleClass
{
    public void Example()
    {
        var newScene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
    }
}
```
