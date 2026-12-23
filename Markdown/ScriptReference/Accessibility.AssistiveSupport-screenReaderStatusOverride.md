---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AssistiveSupport-screenReaderStatusOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AssistiveSupport-screenReaderStatusOverride.html"
source_sha256: 0be8145a7df3f4264169d59f12caa890efb7236998eaf9585137b64c5b85bc59
---

# [AssistiveSupport](Accessibility.AssistiveSupport.md).screenReaderStatusOverride

## Declaration

```csharp
public static Accessibility.AssistiveSupport.ScreenReaderStatusOverride screenReaderStatusOverride;
```

### Description

Whether to override the screen reader status given by the operating system.

Set this property if you need to override the value returned by
[AssistiveSupport.isScreenReaderEnabled](Accessibility.AssistiveSupport-isScreenReaderEnabled.md).
  
  
If this property is set to [AssistiveSupport.ScreenReaderStatusOverride.OSDriven](Accessibility.AssistiveSupport.ScreenReaderStatusOverride.OSDriven.md), its default
value, [AssistiveSupport.isScreenReaderEnabled](Accessibility.AssistiveSupport-isScreenReaderEnabled.md) returns the actual screen reader status given by
the operating system. Otherwise, this property forces [AssistiveSupport.isScreenReaderEnabled](Accessibility.AssistiveSupport-isScreenReaderEnabled.md)
to return a specific value, regardless of the status given by the operating system.
  
  
**Note**: This property does not affect the actual status of the screen reader on the user's device.
