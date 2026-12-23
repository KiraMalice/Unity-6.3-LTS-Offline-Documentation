---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-brightness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-brightness.html"
source_sha256: bd850515b99e052a2d6e351b56754d0970ada3b32eacf321995c7622c63f9495
---

# [Screen](Screen.md).brightness

## Declaration

```csharp
public static float brightness;
```

### Description

Indicates the current brightness of the screen.

The value of this property is a number between 0.0 and 1.0, where 0 represents the minimum and 1.0 represents the maximum brightness of the screen.  
  
**iOS:** The screen brightness changes that your application makes remain in effect until the device is locked, regardless of whether the application is closed. The system brightness is restored the next time the display is turned on.  
  
**Android:** Screen brightness is set by adjusting `[screenBrightness](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#screenBrightness)` in layout parameters of a window. This does not affect the brightness level set in the **Display Brightness** setting of the device. Set this property to a value less than 0 to revert to the device's default preferred screen brightness. **Note**: Applying the screen brightness is not instantaneous. If you query this property immediately after setting it, it may still return the previous value until the change has been applied.
