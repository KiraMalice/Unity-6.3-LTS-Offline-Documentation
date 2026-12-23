---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnApplicationFocus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnApplicationFocus.html"
source_sha256: 9783301c9d4bcc25c0fbc779ee1e5c848036079d79733e5e776152f02dd139f3
---

# [MonoBehaviour](MonoBehaviour.md).OnApplicationFocus(bool)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| hasFocus | True if the GameObjects have focus, else False. |

### Description

Sent to all GameObjects when the player gets or loses focus.

[OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) is called when the application loses or
gains focus. Alt-tabbing or Cmd-tabbing can take focus away from the Unity
application to another desktop application. This causes the GameObjects to receive
an [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) call with the argument set to false. When the user
switches back to the Unity application, the GameObjects receive an [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md)
call with the argument set to true.  
  
 [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) can be a co-routine; to do this, use the yield statement
in the function. Implemented this way, it is evaluated twice during the initial
frame: first as an early notification, and secondly during the normal co-routine update step.  
  
On Android, when the on-screen keyboard is enabled, it causes an [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md)( false ) event.
If you press **Home** when the keyboard is enabled, the [OnApplicationPause](MonoBehaviour.OnApplicationPause.md)() event is called instead of the [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md)() event.  
  
**Note**: If the Editor is in Play mode, [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) is called when the Game view loses or gains focus.
If an external application (meaning an application other than Unity) has focus, and you click a different Editor tab, ::OnApplicationFocus is called twice in one frame.
The first time, [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) is called with hasFocus set to true because the Game view regains focus when Unity regains focus.
The second time, [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) is called with hasFocus set to false because the Game view loses focus to the Editor tab that was clicked.  
  
To minimize the number of times [OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) is called when the Editor is in Play mode, and you are using the rest of the Editor, drag the Game view into a floating window.

```csharp
using UnityEngine;

public class AppPaused : MonoBehaviour
{
    bool isPaused = false;

    void OnGUI()
    {
        if (isPaused)
            GUI.Label(new Rect(100, 100, 50, 30), "Game paused");
    }

    void OnApplicationFocus(bool hasFocus)
    {
        isPaused = !hasFocus;
    }

    void OnApplicationPause(bool pauseStatus)
    {
        isPaused = pauseStatus;
    }
}
```
