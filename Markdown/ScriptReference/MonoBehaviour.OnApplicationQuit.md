---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnApplicationQuit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnApplicationQuit.html"
source_sha256: 92246d03a41abb1b59dabde2acf7bce16e05c6a8872e784433ad41c89eac5638
---

# [MonoBehaviour](MonoBehaviour.md).OnApplicationQuit()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Sent to all active GameObjects before the application quits.

In the Editor, Unity calls `OnApplicationQuit` when exiting Play mode. It's called on all script components, even if the component is disabled. Unity doesn't send this message to inactive GameObjects.   
  
Platform-specific considerations:

- iOS applications suspend rather than quit, so `OnApplicationQuit` won't be called. Use [MonoBehaviour.OnApplicationPause](MonoBehaviour.OnApplicationPause.md) instead for handling app suspension and cleanup.
- On Windows Store Apps and Windows Phone 8.1 there is no application quit event. Use the [MonoBehaviour.OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) for handling app loss of focus.
- The Web platform doesn't support `OnApplicationQuit` because of the way browser tabs close. For a workaround, refer to [Interaction with browser scripting](../Manual/webgl-interactingwithbrowserscripting.md) in the manual.
- If the user suspends your application on a mobile platform, the operating system can quit the application to free up resources. In this case, depending on the operating system, Unity might be unable to call this method. On mobile platforms, don't rely on this method to save the state of your application. Instead, consider every loss of application focus as the exit of the application and use [MonoBehaviour.OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) to save any data.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnApplicationQuit()
    {
        Debug.Log("Application ending after " + Time.time + " seconds");
    }
}
```
