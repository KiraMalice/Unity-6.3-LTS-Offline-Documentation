---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.iOS-sdkVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.iOS-sdkVersion.html"
source_sha256: bf9cd01d554b78daf582b8907cc0f75533f62ea131ca6dcb33dc8e915d6e700e
---

# [PlayerSettings.iOS](PlayerSettings.iOS.md).sdkVersion

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static iOSSdkVersion sdkVersion;
```

### Description

Set the iOS SDK version to use in the application.

Specify the iOS SDK version your Unity project will use when building for the iOS platform. Select between the following options:

- **DeviceSDK**: Target physical iOS devices for production and submission.
- **SimulatorSDK**: Target the iOS Simulator on macOS for testing when a physical device is unavailable.

```csharp
using UnityEditor;
using UnityEditor.iOS;

// Save this code in the Editor folder of your Project. When you save, Unity compiles this script and changes the settings. 

public static class UpdateiOSSdkVersion
{
    [InitializeOnLoadMethod]
    public static void UpdateiOSSdkVersionAutomatically()
    {
        // Set the desired iOS SDK version here. Choose one of the following:

        //iOSSdkVersion.DeviceSDK or iOSSdkVersion.SimulatorSDK.

        PlayerSettings.iOS.sdkVersion = iOSSdkVersion.DeviceSDK;

        // Log the result
        UnityEngine.Debug.Log("iOS SDK Version updated to: " + PlayerSettings.iOS.sdkVersion);
    }
}
```

Additional resources: [iOSSdkVersion](iOSSdkVersion.md).
