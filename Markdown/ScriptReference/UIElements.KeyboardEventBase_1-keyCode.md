---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.KeyboardEventBase_1-keyCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.KeyboardEventBase_1-keyCode.html"
source_sha256: eb1b5548dc33be016ebca82977a71968ce8ce7b328ee0ed21715dfb1c711040b
---

# [KeyboardEventBase<T0>](UIElements.KeyboardEventBase_1.md).keyCode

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
