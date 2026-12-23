---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AssistiveSupport-isScreenReaderEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AssistiveSupport-isScreenReaderEnabled.html"
source_sha256: f23aef7e81910ebe3cec6d8595bfff7c14eb68f2e1113ffeaac1911318cbbaf1
---

# [AssistiveSupport](Accessibility.AssistiveSupport.md).isScreenReaderEnabled

## Declaration

```csharp
public static bool isScreenReaderEnabled;
```

### Description

Whether the screen reader is turned on or off on the user's device.

You can use this property to customize your application's interface for screen reader users. For example,
you might want visual elements that usually disappear quickly to persist onscreen for screen reader users.
  
  
You can also subscribe to the [AssistiveSupport.screenReaderStatusChanged](Accessibility.AssistiveSupport-screenReaderStatusChanged.md) event to determine
when the user turns the screen reader on or off.
  
  
To manage system resources efficiently, setting [AssistiveSupport.activeHierarchy](Accessibility.AssistiveSupport-activeHierarchy.md) only takes
effect if the value of this property is `true`.
