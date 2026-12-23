---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-backgroundLoadingPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-backgroundLoadingPriority.html"
source_sha256: 7eeae34b3d67f9de6bb810339edb0df1162c4ec5b40649dddcb49277a02022a7
---

# [Application](Application.md).backgroundLoadingPriority

## Declaration

```csharp
public static ThreadPriority backgroundLoadingPriority;
```

### Description

Priority of background loading thread.

Lets you control how long it takes to load data asynchronously vs performance impact on the game while loading in the background.  
  
**Note**: This setting has no effect in the Editor; it only applies in a built Player.  
  
Asynchronous load functions that load objects ([Resources.LoadAsync](Resources.LoadAsync.md), [AssetBundle.LoadAssetAsync](AssetBundle.LoadAssetAsync.md), AssetBundle.LoadAllAssetAsync), scenes ([SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md)) do data read and deserialization on a separate background loading thread and object integration on a main thread.
*Integration* depends on an object type and for textures, meshes means uploading data to the GPU, audio clips prepare data for playing.  
  
To avoid hiccups we limit *integration* time on a main thread depending on [backgroundLoadingPriority](Application-backgroundLoadingPriority.md) value:  
- [ThreadPriority.Low](ThreadPriority.Low.md) - 2ms  
- [ThreadPriority.BelowNormal](ThreadPriority.BelowNormal.md) - 4ms  
- [ThreadPriority.Normal](ThreadPriority.Normal.md) - 10ms  
- [ThreadPriority.High](ThreadPriority.High.md) - 50ms  
This value defines the maximum time all asynchronous operations can spend within a single frame on a main thread.  
  
The default value is [ThreadPriority.BelowNormal](ThreadPriority.BelowNormal.md), however some platforms override it:

- Universal Windows Platform - [ThreadPriority.High](ThreadPriority.High.md)
- Consoles - [ThreadPriority.Normal](ThreadPriority.Normal.md)

Background loading thread uses [backgroundLoadingPriority](Application-backgroundLoadingPriority.md) directly. This property's value is passed to the operating system as that thread's scheduling priority, with no conversion or indirection.  
  
The Profiler marker **Application.Integrate Assets in Background** lets you optimize background loading.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Example1()
    {
        // Load as much data as possible, as a result frame rate will drop.
        // Good for fast loading when showing progress bars.

        Application.backgroundLoadingPriority = ThreadPriority.High;
    }

    void Example2()
    {
        // Load data very slowly and try not to affect performance of the game.
        // Good for loading in the background while the game is playing.

        Application.backgroundLoadingPriority = ThreadPriority.Low;
    }
}
```

Additional resources: [ThreadPriority](ThreadPriority.md) enum, [AsyncOperation.priority](AsyncOperation-priority.md).
