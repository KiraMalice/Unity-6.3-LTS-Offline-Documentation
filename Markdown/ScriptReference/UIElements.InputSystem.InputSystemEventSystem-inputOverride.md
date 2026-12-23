---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InputSystem.InputSystemEventSystem-inputOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InputSystem.InputSystemEventSystem-inputOverride.html"
source_sha256: f0f260c3fa724bb7b3016979c8b06cd729528f03d8c6011817fff9ca9efcbea8
---

**Method group is Obsolete**

# [InputSystemEventSystem](UIElements.InputSystem.InputSystemEventSystem.md).inputOverride

## Declaration

```csharp
Obsolete 

public InputWrapper inputOverride;
```

### Description

Overrides the default input when NavigationEvents are sent.

Use this override to bypass the default input system with your own input system.
This is useful when you want to send fake input to the event system.
This property will be ignored if the New Input System is used.
