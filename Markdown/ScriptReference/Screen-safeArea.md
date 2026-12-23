---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-safeArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-safeArea.html"
source_sha256: 252728ebe91d4a2924a97c4d6dec3cd81e5a366e69e44356703f69f45f369aaa
---

# [Screen](Screen.md).safeArea

## Declaration

```csharp
public static Rect safeArea;
```

### Description

Returns the safe area of the screen in pixels (Read Only).

On some displays, certain areas of the screen might not be visible to the user.
This might be because the display's shape is non-rectangular or in the case of TV displays, it can be caused by overscan.
Avoid placing user interface elements in areas outside the safe area rectangle.
The maximum size of the safe area is the screen resolution in pixels and is defined as `Rect(0, 0, Screen.width, Screen.height)`.  
  
**Note:** `Screen.safeArea` is relative to the application window, not the physical device screen. On Android 14 (API level 34) and earlier, if [PlayerSettings.Android.renderOutsideSafeArea](PlayerSettings.Android-renderOutsideSafeArea.md) is disabled, Unity resizes the application window to fit the device safe area. The returned [Rect](Rect.md) typically equals `Rect(0, 0, Screen.width, Screen.height)`, because the window no longer includes unsafe regions.  
  
**Note:** On Android 15 (API level 35) and later, [PlayerSettings.Android.renderOutsideSafeArea](PlayerSettings.Android-renderOutsideSafeArea.md) has no effect. The application always renders into the display cutout (notch) area, so `Screen.safeArea` excludes it. Use `Screen.safeArea` to position important and interactive user interface elements.  
  
**Note:** The origin of the safe area is located at the bottom-left corner of the screen. Therefore, if you intend to use `Screen.safeArea` or [Screen.cutouts](Screen-cutouts.md) with a UI system like [UI Toolkit](../Manual/UIElements.md), where origin is at the top-left corner, you must invert the coordinates. The following code snippet demonstrates how to do that:  
  
`var safeAreaForUIToolkit = new Rect(Screen.safeArea.x, Screen.height - Screen.safeArea.y, Screen.safeArea.width, Screen.safeArea.height);`  
  
The following image depicts how the safe area and cutouts appear on Google Pixel 7 Pro (API 35) in portrait and landscape modes. The green area is the safe area, while the red area is a cutout.  
  
![](../../StaticFiles/ScriptRefImages/Android_GooglePixel7Pro_API35.png)  
  
Safe area and cutouts on Google Pixel 7 Pro (API 35) in portrait and landscape modes
