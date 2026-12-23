---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidApplication.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidApplication.html"
source_sha256: 066d64f1f4b516aa523906024fb058c70e3d63cc8d94ed74a848a204b5c8187c
---

# AndroidApplication

class in
UnityEngine.Android

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Use this class to access the runtime data of your Android application.

### Static Properties

| Property | Description |
| --- | --- |
| [currentActivity](Android.AndroidApplication-currentActivity.md) | Indicates the Java instance of the current activity. |
| [currentConfiguration](Android.AndroidApplication-currentConfiguration.md) | Provides current configuration for the running application. |
| [currentContext](Android.AndroidApplication-currentContext.md) | Indicates the Java instance of the current context. |
| [unityPlayer](Android.AndroidApplication-unityPlayer.md) | Indicates the Unity bridge Java instance used by an activity or a service. |

### Static Methods

| Method | Description |
| --- | --- |
| [InvokeOnUIThread](Android.AndroidApplication.InvokeOnUIThread.md) | Invokes delegate on Android application's UI thread. |
| [InvokeOnUnityMainThread](Android.AndroidApplication.InvokeOnUnityMainThread.md) | Invokes delegate on Android application's main thread. |

### Events

| Event | Description |
| --- | --- |
| [onConfigurationChanged](Android.AndroidApplication-onConfigurationChanged.md) | A callback to detect the device configuration changes when the application is running. |
