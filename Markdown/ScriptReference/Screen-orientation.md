---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-orientation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-orientation.html"
source_sha256: 517507b763cf76f95e1f6554dbb8d64dea8fcfd62d5738f49541e5428c136dd2
---

# [Screen](Screen.md).orientation

## Declaration

```csharp
public static ScreenOrientation orientation;
```

### Description

Specifies logical orientation of the screen.

The default value is taken from the [Default Orientation](PlayerSettings-defaultInterfaceOrientation.md) property in [Player Settings](../Manual/class-PlayerSettings.md). Currently screen orientation is only relevant on mobile platforms.
For example, if a mobile device has a resolution of 480x320, the horizontal orientation is treated as 480x320 resolution and vertical orientation is 320x480.  
  
**Note:** The logical orientation affects not only screen orientation, but
also touch coordinates. You should expect drastic changes in the touch
positions after changing logical orientation, because touch positions
are rotated clockwise or counter-clockwise to match screen
coordinates.  
  
**Web**: On Web, this property's functionality depends on the browser's `ScreenOrientation.lock()` method. For current browser compatibility information, refer to [caniuse.com/wf-screen-orientation-lock](https://caniuse.com/wf-screen-orientation-lock). Most browsers prefer to avoid locking web content and instead let the user choose the orientation in system settings.  
  
**Android**: On Android devices with large screens, such as tablets and unfolded foldable devices, Android can ignore the requested orientation. Instead of rotating the screen, Android letterboxes the app in the requested orientation, and the user's rotation lock decides how the screen is rotated. To support these devices, set this property to [ScreenOrientation.AutoRotation](ScreenOrientation.AutoRotation.md) and make sure your app works in every orientation that [autorotateToPortrait](Screen-autorotateToPortrait.md), [autorotateToPortraitUpsideDown](Screen-autorotateToPortraitUpsideDown.md), [autorotateToLandscapeLeft](Screen-autorotateToLandscapeLeft.md), and [autorotateToLandscapeRight](Screen-autorotateToLandscapeRight.md) enable. For more information, refer to [Device compatibility mode](https://developer.android.com/guide/practices/device-compatibility-mode) in the Android developer documentation.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Start in landscape mode
    void Start()
    {
        Screen.orientation = ScreenOrientation.LandscapeLeft;
    }
}
```

If the value is set to [ScreenOrientation.AutoRotation](ScreenOrientation.AutoRotation.md) then the screen selects from any of the options (enabled by [autorotateToPortrait](Screen-autorotateToPortrait.md), etc) automatically as the device orientation changes.  
  
Additional resources: [ScreenOrientation](ScreenOrientation.md).
