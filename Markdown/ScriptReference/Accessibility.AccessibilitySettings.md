---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilitySettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilitySettings.html"
source_sha256: c2e7e31bcd20a7136f1fa1148b52667a737740905c46c93f1671019c225c7c7d
---

# AccessibilitySettings

class in
UnityEngine.Accessibility

/

Implemented in:[UnityEngine.AccessibilityModule](UnityEngine.AccessibilityModule.md)

## Declaration

```csharp

```

### Description

Access point to system accessibility settings on the user's device and to events that trigger when the user changes
these settings.

These APIs provide information about the user's accessibility preferences and can be used to adapt an application's
UI according to the accessibility settings on the user's device. Their values are read-only and are updated when the
user changes them in the system settings.
  
  
These APIs are currently supported on the following platforms:

- [RuntimePlatform.Android](RuntimePlatform.Android.md)
- [RuntimePlatform.IPhonePlayer](RuntimePlatform.IPhonePlayer.md)

Additional resources:

- [Accessibility for mobile applications](../Manual/accessibility.md)
- [Sample project using the accessibility APIs](https://github.com/Unity-Technologies/a11y-public-sample )

### Static Properties

| Property | Description |
| --- | --- |
| [fontScale](Accessibility.AccessibilitySettings-fontScale.md) | The font scale set by the user in the system settings. |
| [isBoldTextEnabled](Accessibility.AccessibilitySettings-isBoldTextEnabled.md) | Whether bold text is enabled in the system settings. |
| [isClosedCaptioningEnabled](Accessibility.AccessibilitySettings-isClosedCaptioningEnabled.md) | Whether closed captioning is enabled in the system settings. |

### Events

| Event | Description |
| --- | --- |
| [boldTextStatusChanged](Accessibility.AccessibilitySettings-boldTextStatusChanged.md) | Event invoked on the main thread when the user changes the bold text setting in the system settings. |
| [closedCaptioningStatusChanged](Accessibility.AccessibilitySettings-closedCaptioningStatusChanged.md) | Event invoked on the main thread when the user changes the closed captioning setting in the system settings. |
| [fontScaleChanged](Accessibility.AccessibilitySettings-fontScaleChanged.md) | Event invoked on the main thread when the user changes the font scale in the system settings. |
