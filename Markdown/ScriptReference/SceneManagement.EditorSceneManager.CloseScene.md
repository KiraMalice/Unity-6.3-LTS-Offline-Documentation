---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.CloseScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.CloseScene.html"
source_sha256: d4417dd3059ac4597b70c7ee00a04999c7f230110fc1ee4103bf6cecaad80e7a
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).CloseScene

## Declaration

```csharp
public static bool CloseScene(SceneManagement.Scene scene,
bool removeScene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene to be closed/removed. |
| removeScene | Bool flag to indicate if the Scene should be removed after closing. |

### Returns

**bool**
Returns true if the Scene is closed/removed.

### Description

Close the Scene. If removeScene flag is true, the closed Scene will also be removed from EditorSceneManager.

```csharp
using UnityEngine;
using System.Collections;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;

public class ExampleClass
{
    void Example()
    {
        EditorSceneManager.CloseScene(SceneManager.GetSceneByName("Title Screen"), true);
    }
}
```
