---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-displayOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-displayOptions.html"
source_sha256: 3415f70eaa82ed0904fc8ccdb7058775d26a70abba67758e968e5d2ee80b2a9a
---

# [PlayerSettings.Android](PlayerSettings.Android.md).displayOptions

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidDisplayOptions displayOptions;
```

### Description

Defines Android display settings that determine how your application renders on the Android devices at runtime.

For example, you can use this property to control whether Unity automatically renders the camera output on a secondary screen.  
  
By default, this property enables automatic rendering of the camera output on a secondary screen. The Unity Player renders the camera output in full screen, even when the application is running in the background.  
  
**Note:** Automatic rendering is supported only on screens that the Android system identifies as the [presentation](https://developer.android.com/reference/android/app/Presentation) display and when the [Target Display](../Manual/class-Camera.md) is set to `2` in the Unity Editor.
