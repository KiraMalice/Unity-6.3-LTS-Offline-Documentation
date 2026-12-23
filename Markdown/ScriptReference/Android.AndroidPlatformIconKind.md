---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidPlatformIconKind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidPlatformIconKind.html"
source_sha256: 05c88630d0c6423ccc757ed992f6f9adbc36effb93f4b3670704603c8df592ae
---

# AndroidPlatformIconKind

class in
UnityEditor.Android

## Declaration

```csharp

```

### Description

Contains all Android [PlatformIconKind](PlatformIconKind.md) supported by Unity.

Use this class to configure icons used in your Android application. For detailed information on Android icons, refer to the Android developer documentation on [Android icon design guidelines](https://developer.android.com/guide/practices/ui_guidelines/icon_design.html).  
  
The `UnityEditor.Android` namespace requires Android Build Support and an active Android build target. If your script compiles for multiple platforms, wrap code that uses this API in an `#if UNITY_ANDROID` block.

```csharp
using UnityEditor;
using UnityEditor.Android;
using UnityEditor.Build;
using UnityEngine;

public class AndroidPlatformIconKindSample
{
    public static void SetPlatformIconKindToAdaptive(Texture2D[][] textures)
    {
        var platform = NamedBuildTarget.Android;
        var kind = AndroidPlatformIconKind.Adaptive;
        //Get the existing platform icons for the specified kind
        var icons = PlayerSettings.GetPlatformIcons(platform, kind);

        //Assign textures to each available icon slot
        for (int i = 0; i < icons.Length; i++)
        {
            icons[i].SetTextures(textures[i]);
        }
        //Set the modified icons back to PlayerSettings
        PlayerSettings.SetPlatformIcons(platform, kind, icons);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [Adaptive](Android.AndroidPlatformIconKind.Adaptive.md) | Introduced in Android 8.0 (API level 26). |
