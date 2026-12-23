---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.PostProcessSceneAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.PostProcessSceneAttribute.html"
source_sha256: 69c5eb9185d195b481714ceab9f1905119345a56f21019151a4c6eb14b756bea
---

# PostProcessSceneAttribute

class in
UnityEditor.Callbacks

/

Inherits from:[CallbackOrderAttribute](CallbackOrderAttribute.md)

## Declaration

```csharp

```

### Description

Add this attribute to a method to get a notification just after building the Scene.

A method with this attribute will also get called when entering Playmode, when [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md) is called.  
  
 `PostProcessSceneAttribute` has an option to provide an order index in the callback, starting at 0. This is useful if you have more than one OnPostprocessScene callback, and you would like them to be called in a certain order. Callbacks are called in order, starting at zero.  
  
 **Note:** If there are no new changes to the scene since the previous Player build, Unity doesn't rebuild the scene but uses cached Player data instead. In this case the `PostProcessSceneAttribute` callback is not called. To ensure an unchanged scene rebuilds, you can either modify the scene or clear the build cache with [BuildOptions.CleanBuildCache](BuildOptions.CleanBuildCache.md). Using [EditorSceneManager.MarkSceneDirty](SceneManagement.EditorSceneManager.MarkSceneDirty.md) alone is not sufficient to trigger the callback.  
  
 Additional resources: [IProcessSceneWithReport](Build.IProcessSceneWithReport.md), [Incremental Build Pipeline](../Manual/building-introduction.md)

```csharp
// C# example:
// Automatically creates a game object with a primitive mesh renderer and appropriate collider.
using UnityEngine;
using UnityEditor;
using UnityEditor.Callbacks;

public class MyScenePostprocessor {
    [PostProcessSceneAttribute (2)]
    public static void OnPostprocessScene() {
        GameObject cube = GameObject.CreatePrimitive(PrimitiveType.Cube);
        cube.transform.position = new Vector3(0.0f, 0.5f, 0.0f);
    }
}
```

### Inherited Members
