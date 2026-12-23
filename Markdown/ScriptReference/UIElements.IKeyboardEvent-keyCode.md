---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IKeyboardEvent-keyCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IKeyboardEvent-keyCode.html"
source_sha256: 1a43137b3a5c6607ae9b94d2e8fe1e18d5b3cf55960684bf02e88525f335ba5f
---

# [IKeyboardEvent](UIElements.IKeyboardEvent.md).keyCode

## Declaration

```csharp
public KeyCode keyCode;
```

### Description

The key code.

This is the code of the physical key that was pressed. It doesn't take into account the keyboard
layout, and it displays modifier keys, since a key was pressed. For example, pressing the "A" key
will cause this property to return KeyCode.A regardless of whether the Shift key is pressed or not.
The Shift key itself returns KeyCode.LeftShift since it is a physical key on the keyboard.
