---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.AccessibilityModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.AccessibilityModule.html"
source_sha256: 2bf85263a494c33439a3e8c6c35cd191cfeb218db8f8959915713c4ee096158f
---

# UnityEngine.AccessibilityModule

## Declaration

```csharp

```

### Description

The Accessibility module includes APIs and tools that facilitate the development of accessible user experiences in Unity.

This module is enabled by default in all new projects. To enable it in an older project, do the following in the Unity Editor:

1. Select **Window** > **Package Management** > **Package Manager** to open the **Package Manager**.
2. Select the **Built-in** section.
3. Select the **Accessibility** module and click **Enable**.

Alternatively, you can add this line to the **Packages/manifest.json** file to enable the module: `"com.unity.modules.accessibility": "1.0.0",`  
  
Additional resources:

- [Accessibility for mobile applications](../Manual/accessibility.md)
- [Sample project using the accessibility APIs](https://github.com/Unity-Technologies/a11y-public-sample)

### Classes

| Class | Description |
| --- | --- |
| [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md) | The hierarchy data model that the screen reader uses to navigate and interact with a Unity application. |
| [AccessibilityNode](Accessibility.AccessibilityNode.md) | A node in the AccessibilityHierarchy representing a visual element, such as a UI element or an element that is part of your game, that needs to be accessible to the screen reader. |
| [AccessibilitySettings](Accessibility.AccessibilitySettings.md) | Access point to system accessibility settings on the user's device and to events that trigger when the user changes these settings. |
| [AssistiveSupport](Accessibility.AssistiveSupport.md) | Access point to APIs that enable applications made with Unity to support assistive technologies. |
| [VisionUtility](Accessibility.VisionUtility.md) | A class containing methods to assist with accessibility for users with different vision capabilities. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AccessibilityRole](Accessibility.AccessibilityRole.md) | Options for defining the role of an AccessibilityNode to screen readers. |
| [AccessibilityScrollDirection](Accessibility.AccessibilityScrollDirection.md) | Describes the direction of a scrolling action. |
| [AccessibilityState](Accessibility.AccessibilityState.md) | Options for defining the state of an AccessibilityNode to screen readers. |
