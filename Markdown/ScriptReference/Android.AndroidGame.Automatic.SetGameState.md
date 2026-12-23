---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidGame.Automatic.SetGameState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidGame.Automatic.SetGameState.html"
source_sha256: 8a6df5dd284ce3b56533c3e9b92b0a99abfe52411df4208a90c4592a71d9fa48
---

# [AndroidGame.Automatic](Android.AndroidGame.Automatic.md).SetGameState

## Declaration

```csharp
public static void SetGameState(Android.AndroidGameState mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mode | [AndroidGameState](Android.AndroidGameState.md) value. |

### Description

Sets the current [AndroidGameState](Android.AndroidGameState.md) to be used for [Automated game state hinting in Unity](../Manual/android-game-state-hinting.md). Requires API level 33 (Android 13).

You can set the mode parameter based on the current game state. For example, you can use [AndroidGameState.None](Android.AndroidGameState.None.md) for displaying the game menu and [AndroidGameState.GamePlayInterruptible](Android.AndroidGameState.GamePlayInterruptible.md) or [AndroidGameState.GamePlayUninterruptible](Android.AndroidGameState.GamePlayUninterruptible.md) during the gameplay.   
  
Once set, the mode remains unchanged until you call this method again. However, if the game is interrupted by a full-screen video or a full-screen ad, the mode automatically changes to [AndroidGameState.Content](Android.AndroidGameState.Content.md).  
  
When target device does not support the required API level, no action is taken.

```csharp
using UnityEngine;
using UnityEngine.Android;

public class MainMenu : MonoBehaviour
{
    void Start()
    {
        AndroidGame.Automatic.SetGameState(AndroidGameState.None);
    }
}
```
