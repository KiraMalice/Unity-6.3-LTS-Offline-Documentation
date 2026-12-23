---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AssistiveSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AssistiveSupport.html"
source_sha256: a8cb2b36f1a060dd5d59ffa015b6e0b38a6ce91eeb58be180c31c681861fe802
---

# AssistiveSupport

class in
UnityEngine.Accessibility

/

Implemented in:[UnityEngine.AccessibilityModule](UnityEngine.AccessibilityModule.md)

## Declaration

```csharp

```

### Description

Access point to APIs that enable applications made with Unity to support assistive technologies.

By default, applications made with Unity are incompatible with screen readers because they use Unityʼs own UI
systems, which are not accessible to assistive technologies. This means that while the screen reader is on, it
is impossible to interact with a Unity application.
  
  
You can use this class, along with [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md) and [AccessibilityNode](Accessibility.AccessibilityNode.md), to
make your Unity application natively communicate with and send necessary information to screen readers.
  
  
These APIs are currently supported on the following platforms:

- [RuntimePlatform.Android](RuntimePlatform.Android.md) - starting with Android 8.0 (API level 26)
- [RuntimePlatform.IPhonePlayer](RuntimePlatform.IPhonePlayer.md)
- [RuntimePlatform.OSXPlayer](RuntimePlatform.OSXPlayer.md)
- [RuntimePlatform.WindowsPlayer](RuntimePlatform.WindowsPlayer.md)

**Note**: These APIs might result in slight behavior differences across platforms. However, they are consistent
with the behavior of native user interfaces on each platform and conform to user expectations. Their behavior
might not be identical to native user interfaces, but it is a close replica. APIs that behave differently across
platforms have those differences described in their documentation.
  
  
Additional resources:

- [Accessibility for mobile applications](../Manual/accessibility.md)
- [Sample project using the accessibility APIs](https://github.com/Unity-Technologies/a11y-public-sample )
- [TalkBack user guide for Android](https://support.google.com/accessibility/android/topic/3529932?ref_topic=9078845 )
- [VoiceOver user guide for iOS](https://support.apple.com/en-us/guide/iphone/iph3e2e415f/ios )
- [Narrator user guide for Windows](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1 )
- [VoiceOver user guide for macOS](https://support.apple.com/en-us/guide/voiceover/welcome/mac )

### Static Properties

| Property | Description |
| --- | --- |
| [activeHierarchy](Accessibility.AssistiveSupport-activeHierarchy.md) | The accessibility hierarchy that is currently accessible to screen readers. |
| [isScreenReaderEnabled](Accessibility.AssistiveSupport-isScreenReaderEnabled.md) | Whether the screen reader is turned on or off on the user's device. |
| [notificationDispatcher](Accessibility.AssistiveSupport-notificationDispatcher.md) | Service used to send accessibility notifications to the screen reader. |
| [screenReaderStatusOverride](Accessibility.AssistiveSupport-screenReaderStatusOverride.md) | Whether to override the screen reader status given by the operating system. |

### Events

| Event | Description |
| --- | --- |
| [nodeFocusChanged](Accessibility.AssistiveSupport-nodeFocusChanged.md) | Event invoked on the main thread when the user changes the screen reader focus by navigating to a different accessibility node. |
| [screenReaderStatusChanged](Accessibility.AssistiveSupport-screenReaderStatusChanged.md) | Event invoked on the main thread when the user turns the screen reader on or off. |
