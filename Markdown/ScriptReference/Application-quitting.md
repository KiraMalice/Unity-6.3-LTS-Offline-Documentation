---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-quitting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-quitting.html"
source_sha256: 165a00a7944527d4c17e61765583fdf573c756ee416dca2d2bc99548926f6b55
---

# [Application](Application.md).quitting

## Declaration

```csharp

```

### Description

Unity raises this event when the Player application is quitting.

Add an event handler to this event to receive a notification that the application is quitting.  
  
**Notes**: The `Application.quitting` event is raised when the quitting process cannot be cancelled. Examples of when this event is not raised are: when the Player is forced to quit or if there is a crash. `Application.quitting` is invoked when exiting Play mode.  
  
**Android**: When an Android application is paused, the `Application.quitting` event doesn't get detected. This is because in the [paused state](https://developer.android.com/guide/components/activities/activity-lifecycle#onpause), the `activity` is no longer visible. As an alternative approach, consider using [OnApplicationFocus(bool)](MonoBehaviour.OnApplicationFocus.md) or [OnApplicationPause(bool)](MonoBehaviour.OnApplicationPause.md). `OnApplicationFocus(bool)` is called when the application loses or gains focus. `OnApplicationPause(bool)` is called when the application pauses on losing focus or resumes on regaining focus.   
  
**UWP**: On UWP apps, there's no application quit event; therefore, consider using `OnApplicationFocus` event when `focusStatus` equals false.  
  
To prevent the Player application from quitting, refer to the [Application.wantsToQuit](Application-wantsToQuit.md) event.  
  
Additional resources: [The activity lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle)

```csharp
using UnityEngine;

public class PlayerQuitExample
{
    static void Quit()
    {
        Debug.Log("Quitting the Player");
    }

    [RuntimeInitializeOnLoadMethod]
    static void RunOnStart()
    {
        Application.quitting += Quit;
    }
}
```

Additional resources: [Application.wantsToQuit](Application-wantsToQuit.md).
