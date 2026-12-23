---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.CreateScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.CreateScene.html"
source_sha256: 69a2c1b1bc78725ee3f001291bcfdeabff8476e860bb57438a61b2e62133a287
---

# [SceneManager](SceneManagement.SceneManager.md).CreateScene

## Declaration

```csharp
public static SceneManagement.Scene CreateScene(string sceneName);
```

## Declaration

```csharp
public static SceneManagement.Scene CreateScene(string sceneName,
SceneManagement.CreateSceneParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneName | The name of the new Scene. It cannot be empty or null, or same as the name of the existing Scenes. |
| parameters | Various parameters used to create the Scene. |

### Returns

**Scene**
A reference to the new Scene that was created, or an invalid Scene if creation failed.

### Description

Create an empty new Scene at runtime with the given name.

The new Scene will be opened additively into the hierarchy alongside any existing Scenes that are currently open. The path of the new Scene will be empty. This function is for creating Scenes at runtime. To create a Scene at edit-time (for example, when making an editor script or tool which needs to create Scenes), use [EditorSceneManager.NewScene](SceneManagement.EditorSceneManager.NewScene.md).

```csharp
using UnityEngine.SceneManagement;
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public void Awake()
    {
        Scene newScene = SceneManager.CreateScene("My New Scene");
    }
}
```
