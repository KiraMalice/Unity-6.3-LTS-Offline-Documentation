---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-sceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-sceneCullingMask.html"
source_sha256: 2865ea86e3dc82095d0e7e40e00f3ff75b0e9a4bb47645f816d77ef9635684f6
---

# [GameObject](GameObject.md).sceneCullingMask

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public ulong sceneCullingMask;
```

### Description

The Scene culling mask defined for the GameObject. (Read Only)

Unity uses [SceneCullingMasks](SceneManagement.SceneCullingMasks.md) to determine which scene to render the GameObject in. The `sceneCullingMask` is a bitfield stored as an unsigned 64-bit integer [ulong](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/integral-numeric-types). Cameras only render an object in a scene if the bits set on the Scene's mask (retrievable with[EditorSceneManager.GetSceneCullingMask](SceneManagement.EditorSceneManager.GetSceneCullingMask.md)) match those in the object's `sceneCullingMask`.

```csharp
using UnityEngine;
using UnityEditor.SceneManagement;

[ExecuteInEditMode]
public class ExampleClass : MonoBehaviour
{
    
    void Start()
    {
        //Check if gameObject is visible in scene
        if(gameObject.sceneCullingMask == EditorSceneManager.GetSceneCullingMask(gameObject.scene))
        {
            Debug.Log("Object is visible");
        }
        else
        {
            Debug.Log("Object is not visible");
        }
    }
}
```

Additional resources: [SceneCullingMasks](SceneManagement.SceneCullingMasks.md), [Camera.overrideSceneCullingMask](Camera-overrideSceneCullingMask.md), [EditorSceneManager.SetSceneCullingMask](SceneManagement.EditorSceneManager.SetSceneCullingMask.md)
