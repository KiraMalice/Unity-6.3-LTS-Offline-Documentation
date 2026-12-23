---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Device-deferSystemGesturesMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Device-deferSystemGesturesMode.html"
source_sha256: 9aed66d8301daf0657dc5f6bd291b693135037a8cd54a46205dac355397248d5
---

# [Device](iOS.Device.md).deferSystemGesturesMode

## Declaration

```csharp
public static iOS.SystemGestureDeferMode deferSystemGesturesMode;
```

### Description

Defer system gestures until the second swipe on specific edges.

Select one or more edges that users must swipe twice to enact system gestures.  
  
On iOS devices, users can perform actions by swiping from different edges of the screen. For example, you can naviagte home by swiping up from the bottom of the screen. This can cause issues with games that use swiping for interaction.   
  
Use `deferSystemGesturesMode` to control which screen edge gestures the system waits for before responding to the second swipe. The first swipe is ignored to help prevent unintentional actions in the app. The iOS Human Interface Guidelines do not recommend turning on this setting, as it could confuse users.  
  
**Note**: The initial value of this setting is defined by the [PlayerSettings.iOS.deferSystemGesturesMode](PlayerSettings.iOS-deferSystemGesturesMode.md) property.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.iOS;

public class Sample_deferSystemGesturesMode  
{

    void DeferSystemGesturesRuntimeExample()
    {
        // Print current deferSystemGesturesMode value to the console
        Debug.Log(Device.deferSystemGesturesMode.ToString());

        // Set up settings to always prioritize system gestures
        Device.deferSystemGesturesMode = SystemGestureDeferMode.None;

        // Set up settings to defer all system gestures and prioritize your game input
        Device.deferSystemGesturesMode = SystemGestureDeferMode.All;

        // Set up settings to defer system gesture from the top edge of the screen (Control Center, Notifications, etc)
        Device.deferSystemGesturesMode = SystemGestureDeferMode.TopEdge;

        // Set up settings to defer system gesture from multiple edges of the screen
        Device.deferSystemGesturesMode = SystemGestureDeferMode.TopEdge | SystemGestureDeferMode.BottomEdge;

    }
}
```
