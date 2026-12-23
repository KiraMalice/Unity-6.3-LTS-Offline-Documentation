---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AssistiveSupport-screenReaderStatusChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AssistiveSupport-screenReaderStatusChanged.html"
source_sha256: 67b545318c391ae474a6424f94d205423d052b444efa427c6bbc84108eb5b7c9
---

# [AssistiveSupport](Accessibility.AssistiveSupport.md).screenReaderStatusChanged

## Declaration

```csharp

```

### Description

Event invoked on the main thread when the user turns the screen reader on or off.

Subscribe to this event to activate your [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md) (see
[AssistiveSupport.activeHierarchy](Accessibility.AssistiveSupport-activeHierarchy.md)) and if you need to customize your application's interface
for screen reader users.
  
  
You can also use [AssistiveSupport.isScreenReaderEnabled](Accessibility.AssistiveSupport-isScreenReaderEnabled.md) to determine whether the screen reader
is turned on or off.
