---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-sleepTimeout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-sleepTimeout.html"
source_sha256: b8e29f10f5f96a03c19e633e78431b526424ba988cba0e2e60c82f88c67aac75
---

# [Screen](Screen.md).sleepTimeout

## Declaration

```csharp
public static int sleepTimeout;
```

### Description

A power-saving setting that lets the screen dim after a period of user inactivity.

This setting is most useful for handheld devices, as it lets the operating system preserve battery life.  
  
On mobile devices that use the accelerometer as the main source of input, consider setting `sleepTimeout` to [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md) during gameplay, and restoring [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md) in menus or while the game is paused.  
  
The valid values are [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md) and [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md). Unity doesn't support setting a fixed number of seconds. Unity treats any other value as [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md). The default value and the value the getter returns vary by platform:

- On Android, the default value is [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md), and the getter returns the actual system screen-off timeout value, in seconds.
- On iOS and tvOS, the default value is [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md). The getter returns only [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md) or [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md), never a specific number of seconds. When you launch an iOS app from Xcode, the device doesn't auto-lock, even if `sleepTimeout` is set to [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md). The device locks as normal when you launch the app from the home screen.
- On the macOS Standalone Player, the default value is [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md), which prevents the display and the system from sleeping while the application runs. If you set `sleepTimeout` to [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md), the display and the system sleep according to the user's sleep settings in macOS. The getter only returns [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md) or [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md).
- On the Windows Standalone Player, the default value is [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md). The getter only returns [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md) or [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md).
- On Universal Windows Platform (UWP), the default value is [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md). The getter only returns [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md) or [SleepTimeout.SystemSetting](SleepTimeout.SystemSetting.md).
- On the Web platform, `sleepTimeout` always returns [SleepTimeout.NeverSleep](SleepTimeout.NeverSleep.md), and setting it has no effect.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Disable screen dimming
        Screen.sleepTimeout = SleepTimeout.NeverSleep;
    }
}
```

Additional resources: [SleepTimeout](SleepTimeout.md).
