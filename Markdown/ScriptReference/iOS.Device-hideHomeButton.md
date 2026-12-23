---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Device-hideHomeButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Device-hideHomeButton.html"
source_sha256: 62989ed741b262546917e82b8307a8dab8087fc6cf4a98b91a786c32e5426ca0
---

# [Device](iOS.Device.md).hideHomeButton

## Declaration

```csharp
public static bool hideHomeButton;
```

### Description

Specifies whether the home button should be hidden in the iOS build of this application.

On iPhone X the home button is implemented as a system gesture (swipe up from the bottom edge of the screen).
The location of this virtual button is indicated by a white bar.
If this setting is enabled, the home button is hidden from view whenever the user has not touched the screen for several seconds.
Note that iOS Human interface guidelines do not recommend enabling this behavior for applications not containing passive viewing experiences such as viewing a video or a photo slideshow.
The initial value of this setting is defined by `PlayerSettings.iOS.hideHomeButton`.
