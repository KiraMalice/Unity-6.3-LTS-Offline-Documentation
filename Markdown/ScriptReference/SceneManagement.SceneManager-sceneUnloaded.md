---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager-sceneUnloaded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager-sceneUnloaded.html"
source_sha256: 1f8ad00b8ff767f43f2edc37395590c04a2f8d11322c8c0038a74ba2950a5ea9
---

# [SceneManager](SceneManagement.SceneManager.md).sceneUnloaded

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Use a subscription of either a UnityAction<[Scene](SceneManagement.Scene.md)> or a method that takes a [Scene](SceneManagement.Scene.md) type argument. |

### Description

Add a delegate to this to get notifications when a Scene has unloaded.

Rather than being called directly this script code shows use of a delegate. This means the [sceneUnloaded](SceneManagement.SceneManager-sceneUnloaded.md) value is added into a list of delegates.  
  
In the script example below a method call is shown. Specifically a function called OnSceneUnloaded is added to sceneUnloaded. SceneUnloaded is called when the Scene it is associated with is closed. At this point SceneUnloaded should be removed from the [sceneUnloaded](SceneManagement.SceneManager-sceneUnloaded.md) list.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class SceneLoaded1 : MonoBehaviour
{
    public void Start()
    {
        SceneManager.sceneUnloaded += OnSceneUnloaded;
        Debug.Log("Start: SceneLoaded1");
    }

    private void OnSceneUnloaded(Scene current)
    {
        Debug.Log("OnSceneUnloaded: " + current);
    }

    void Update()
    {
        if (Input.GetKey("space"))
        {
            Debug.Log("Quitting Scene1");
            ChangeScene();
        }
    }

    void ChangeScene()
    {
        Debug.Log("Changing to Scene2");

        SceneManager.LoadScene("Scene2");
    }

    void OnDestroy()
    {
        Debug.Log("OnDestroy");
    }
}
```

`SceneLoaded2` simply announces that this is the active Scene.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class SceneLoaded2 : MonoBehaviour
{
    public void Start()
    {
        Debug.Log("SceneLoaded2");
    }
}
```
