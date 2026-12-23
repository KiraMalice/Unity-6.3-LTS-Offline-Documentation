---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/accessibility/module-intro.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/accessibility/module-intro.html"
source_sha256: ea3280c9f9e4acd42afe2a41ad5203ab64f1e2c7c292f544573f500b7cfe47c8
---

# Introduction to the Accessibility module

Accessibility means designing experiences that people with disabilities can use. This includes people who rely on assistive technologies such as screen readers, as well as those who use system settings such as large text or closed captions. For background on disability categories, assistive technologies, and why accessibility matters, refer to [Accessibility concepts](accessibility-concepts/_index.md).

The Unity [Accessibility module](../../ScriptReference/UnityEngine.AccessibilityModule.md) enables games and applications to communicate with native screen readers and respond to the system accessibility settings on the user’s device. This module helps you transform visual interfaces into experiences that everyone can use.

The Accessibility module is enabled by default. If it is not enabled in your project, you can enable it through the [Package Manager](screen-readers-get-started.md#enable-the-accessibility-module).

## Native screen reader support

The major mobile and desktop operating systems have built-in [screen readers](accessibility-concepts/screen-readers-intro.md).

The following table lists the platforms and screen readers that the Accessibility module supports:

| **Platform** | **Screen reader** |
| --- | --- |
| **Android** | [TalkBack](https://support.google.com/accessibility/android/topic/3529932?ref_topic=9078845) |
| **iOS** | [VoiceOver](https://support.apple.com/en-us/guide/iphone/iph3e2e415f/ios) |
| **Windows** | [Narrator](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1) |
| **macOS** | [VoiceOver](https://support.apple.com/en-us/guide/voiceover/welcome/mac) |

You create accessibility metadata that screen readers understand, and the module handles the platform-specific translation automatically.

### Core capabilities

The Accessibility module enables you to:

- Create navigable interfaces for screen reader users
- Provide text alternatives for visual content
- Define semantic roles, such as button, slider, heading, and image
- Expose interactive states, such as disabled, selected, and expanded
- Notify screen readers of dynamic content changes
- Handle screen reader notifications of user actions
- Work alongside any UI system, including Unity UI and custom UI frameworks
- Add screen reader support to any game objects in a 2D or 3D world

**Note**: Because the Accessibility module uses native APIs, the expected behavior of the module’s APIs depends on the platform, operating system version, and screen reader. Always test your application with the target screen readers.

### Limitations

The Accessibility module has the following limitations:

- It supports only the screen readers listed above. It does not cover other screen readers or assistive technologies.
- It does not derive the accessibility hierarchy from your scene or UI automatically. You must create and update the accessibility hierarchy to match what elements you want to expose to screen readers.
- It has no awareness of the scene or UI hierarchy. You must synchronize accessibility data with the visual elements in your own code.
- Due to differences among the platform-native APIs, certain Accessibility module APIs have platform-specific limitations. These are described in the [Accessibility module API documentation](../../ScriptReference/UnityEngine.AccessibilityModule.md).

### Technical overview

Use the [`AssistiveSupport`](../../ScriptReference/Accessibility.AssistiveSupport.md) API to enable screen reader support for your application. This class stores the accessibility hierarchy that you create, allows your application to notify the screen reader of changes in your UI, and notifies your application of events based on user actions.

The Accessibility module uses a node-based [`AccessibilityHierarchy`](../../ScriptReference/Accessibility.AccessibilityHierarchy.md) separate from the `GameObject` hierarchy. You create [`AccessibilityNode`](../../ScriptReference/Accessibility.AccessibilityNode.md) instances that represent visual elements in your UI and game world. Each node has properties that define its label, value, role, state, and relationships to other nodes.

```
Your active Unity scene (visual)                        AssistiveSupport (semantic)
└── Canvas (uGUI) / UI Document (UI Toolkit)            └── AccessibilityHierarchy
    └── Button                                              └── AccessibilityNode
        └── Text: "Start Game"                                  ├── Label: "Start Game"
                                                                └── Role: Button
```

You can use the **Accessibility Hierarchy Viewer** (menu: **Window** > **Accessibility** > **Accessibility Hierarchy Viewer**) during Play mode to view your active accessibility hierarchy in real-time.

### Platform translation

When you set a node’s role, the Accessibility module translates it to the corresponding native API:

| **Platform** | **Native API** | **Native node representation** |
| --- | --- | --- |
| **Android** | [android.view.accessibility](https://developer.android.com/reference/android/view/accessibility/package-summary) | `AccessibilityNodeInfo` with `className` = `"android.widget.Button"` |
| **iOS** | [UIAccessibility](https://developer.apple.com/documentation/uikit/uiaccessibility-protocol?language=objc) | `UIAccessibilityElement` with `accessibilityTraits` = `UIAccessibilityTraitButton` |
| **Windows** | [UI Automation](https://learn.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32) | `IRawElementProviderSimple` with `ControlType` = `UIA_ButtonControlTypeId` |
| **macOS** | [NSAccessibility](https://developer.apple.com/documentation/appkit/nsaccessibilityprotocol?language=objc) | `NSAccessibilityElement` with `accessibilityRole` = `NSAccessibilityButtonRole` |

### Event flow

The following diagram illustrates the flow of events between a screen reader user, the operating system, Unity’s Accessibility module, and your application when a user interacts with an accessible button in your UI:

```
The user activates the button with the screen reader
    → The operating system sends the activation event to Unity
        → Unity translates the event to AccessibilityNode.invoked
            → Your event handler invokes the click event on the button
                → The button responds normally
```

### Supported UI elements

The Accessibility module supports many common [UI elements](../../ScriptReference/Accessibility.AccessibilityRole.md), including the following elements with their expected properties and events:

| **Element** | **Role** | **Properties and events** |
| --- | --- | --- |
| [Button](../UIE-uxml-element-Button.md) | [`AccessibilityRole.Button`](../../ScriptReference/Accessibility.AccessibilityRole.Button.md) | [`AccessibilityNode.invoked`](../../ScriptReference/Accessibility.AccessibilityNode-invoked.md) |
| [Slider](../UIE-uxml-element-Slider.md) | [`AccessibilityRole.Slider`](../../ScriptReference/Accessibility.AccessibilityRole.Slider.md) | [`AccessibilityNode.value`](../../ScriptReference/Accessibility.AccessibilityNode-value.md), [`AccessibilityNode.incremented`](../../ScriptReference/Accessibility.AccessibilityNode-incremented.md), [`AccessibilityNode.decremented`](../../ScriptReference/Accessibility.AccessibilityNode-decremented.md) |
| [Toggle](../UIE-uxml-element-Toggle.md) | [`AccessibilityRole.Toggle`](../../ScriptReference/Accessibility.AccessibilityRole.Toggle.md) | [`AccessibilityState.Selected`](../../ScriptReference/Accessibility.AccessibilityState.Selected.md), [`AccessibilityState.None`](../../ScriptReference/Accessibility.AccessibilityState.None.md) |
| [Text input](../UIE-uxml-element-TextField.md) | [`AccessibilityRole.TextField`](../../ScriptReference/Accessibility.AccessibilityRole.TextField.md) | [`AccessibilityNode.value`](../../ScriptReference/Accessibility.AccessibilityNode-value.md) |
| [Dropdown](../UIE-uxml-element-DropdownField.md) | [`AccessibilityRole.Dropdown`](../../ScriptReference/Accessibility.AccessibilityRole.Dropdown.md) | [`AccessibilityNode.value`](../../ScriptReference/Accessibility.AccessibilityNode-value.md), [`AccessibilityState.Expanded`](../../ScriptReference/Accessibility.AccessibilityState.Expanded.md), [`AccessibilityState.None`](../../ScriptReference/Accessibility.AccessibilityState.None.md), and child nodes for options |

## System accessibility settings

Use the [`AccessibilitySettings`](../../ScriptReference/Accessibility.AccessibilitySettings.md) API to retrieve and listen to updates in the native font scaling, bold text, and closed captions settings on the user’s device, and adjust your UI and game experience accordingly. This improves usability for people with low vision, hearing impairments, and cognitive disabilities, as well as users in noisy or silent environments or those whose first language differs from the language of your game or application.

The accessibility settings APIs are available for **Android** and **iOS**.

## Additional resources

- 📚 **Documentation**: [Accessibility module API reference](../../ScriptReference/UnityEngine.AccessibilityModule.md)
- 👥 **Community**: [Mobile screen reader support in Unity](https://unity.com/blog/engine-platform/mobile-screen-reader-support-in-unity)
- 👥 **Community**: [Desktop screen reader support in Unity](https://discussions.unity.com/t/native-desktop-screen-reader-support-now-available-in-unity-6-3/1681788)
- 📺 **Video**: [Reach new audiences with Accessibility and Localization in Unity 6 (Unite 2025)](https://youtu.be/Ezz7R--kf6c?si=gnPx8uJTcgCF02an)
- ⚙️ **Sample project**: [LetterSpell: example of an accessible Unity application](https://github.com/Unity-Technologies/a11y-public-sample)
- 👥 **Community**: [Unity Discussions: Accessibility](https://discussions.unity.com/tag/Accessibility-Features)
