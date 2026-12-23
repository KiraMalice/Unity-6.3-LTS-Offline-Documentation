---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AssistiveSupport-activeHierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AssistiveSupport-activeHierarchy.html"
source_sha256: 35575101c72f6a85ad4c00016295be85ed49222ccbcc0cc0f168ef65426d0bfe
---

# [AssistiveSupport](Accessibility.AssistiveSupport.md).activeHierarchy

## Declaration

```csharp
public static Accessibility.AccessibilityHierarchy activeHierarchy;
```

### Description

The accessibility hierarchy that is currently accessible to screen readers.

An active [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md) is required to make the content of an application accessible
to screen reader users.
  
  
To manage system resources efficiently, setting this property only takes effect if the screen reader is on,
where the value of [AssistiveSupport.isScreenReaderEnabled](Accessibility.AssistiveSupport-isScreenReaderEnabled.md) is `true`. Similarly, when the
screen reader is turned off, so when the [AssistiveSupport.screenReaderStatusChanged](Accessibility.AssistiveSupport-screenReaderStatusChanged.md) event is
sent with a `false` parameter or when [AssistiveSupport.screenReaderStatusOverride](Accessibility.AssistiveSupport-screenReaderStatusOverride.md) is set to
[AssistiveSupport.ScreenReaderStatusOverride.ForceDisabled](Accessibility.AssistiveSupport.ScreenReaderStatusOverride.ForceDisabled.md), this property is automatically set
to `null`. You must set it each time the screen reader is turned on.
  
  
When this property is set, Unity notifies the screen reader of the new hierarchy by calling
[IAccessibilityNotificationDispatcher.SendScreenChanged](Accessibility.IAccessibilityNotificationDispatcher.SendScreenChanged.md) (with a `null` parameter).
  
  
**Note**: Only the accessibility hierarchy for the application's main window is supported. Content displayed
on additional windows, such as on secondary displays, is not exposed to screen readers.
  
  
**Warning**: Assigning a hierarchy builds its native representation, and setting this property to `null`
tears it down. This has a non-trivial cost on the following platforms:

- **iOS**: Switching the active hierarchy has a high cost that scales with the size of the hierarchy. Avoid setting this property frequently in performance-sensitive code.
- **macOS**: Switching the active hierarchy has a moderate cost that scales with the size of the hierarchy. Doing so frequently can affect performance.
