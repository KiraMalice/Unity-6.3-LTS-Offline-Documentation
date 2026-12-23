---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetPlatformIcons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetPlatformIcons.html"
source_sha256: d6476543e7b7798d6bf5579b9ee26064d22e7677ec7e0a8b1e715ebd78f95ec0
---

# [PlayerSettings](PlayerSettings.md).SetPlatformIcons

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetPlatformIcons(Build.NamedBuildTarget buildTarget,
PlatformIconKind kind,
PlatformIcon[] icons);
```

## Declaration

```csharp
Obsolete 


public static void SetPlatformIcons(BuildTargetGroup platform,
PlatformIconKind kind,
PlatformIcon[] icons);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| kind | The [PlatformIconKind](PlatformIconKind.md) for the platform. |
| icons | The [PlatformIcon](PlatformIcon.md) array from [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md) for the same build target and kind. The array length must match the required slot count. Fill each slot with [PlatformIcon.SetTexture](PlatformIcon.SetTexture.md) or [PlatformIcon.SetTextures](PlatformIcon.SetTextures.md). |

### Description

Assign a list of icons for the specified build target and platform icon kind.

The icons array must be the one returned by [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md) for the same build target and kind; texture assets must be in the project. The [BuildTargetGroup](BuildTargetGroup.md) overload is marked for deprecation in the future; use the [NamedBuildTarget](Build.NamedBuildTarget.md) overload instead.  
  
 Additional resources: [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md), [PlatformIcon.SetTexture](PlatformIcon.SetTexture.md), [PlatformIcon.SetTextures](PlatformIcon.SetTextures.md).   
  
Example: Set application icons for an Android application with the Editor script. Place the script in the `Editor` folder.

```csharp
using UnityEditor.Android;
using UnityEditor;
using UnityEngine;
using UnityEditor.Build;

public static class AndroidPlayerSettingsUtility
{
    // `Adaptive` icons for Android require a background and foreground layer for each icon
    public static void SetIcons(Texture2D[][] textures)
    {
        NamedBuildTarget platform = NamedBuildTarget.Android;
        PlatformIconKind kind = AndroidPlatformIconKind.Adaptive;

        PlatformIcon[] icons = PlayerSettings.GetPlatformIcons(platform, kind);

        //Assign textures to each available icon slot.
        for (int i = 0; i < icons.Length; i++)
        {
            icons[i].SetTextures(textures[i]);
        }
        PlayerSettings.SetPlatformIcons(platform, kind, icons);
    }
}
```

Example: Set application icons for an iOS application with the Editor script. Place the script in the `Editor` folder.

```csharp
using UnityEditor.iOS;
using UnityEditor;
using UnityEngine;
using UnityEditor.Build;

public static class iOSPlayerSettingsUtility
{
    // Setting all `App` icons for iOS
    public static void SetAppIcons(Texture2D[] textures)
    {
        NamedBuildTarget platform = NamedBuildTarget.iOS;
        PlatformIconKind kind = iOSPlatformIconKind.Application;

        PlatformIcon[] icons = PlayerSettings.GetPlatformIcons(platform, kind);

        //Assign textures to each available icon slot.
        for (int i = 0; i < icons.Length; i++)
        {
            icons[i].SetTextures(textures[i]);
        }
        PlayerSettings.SetPlatformIcons(platform, kind, icons);
    }
}
```
