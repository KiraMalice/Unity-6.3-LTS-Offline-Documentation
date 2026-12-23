---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseEventBase_1-pressedButtons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseEventBase_1-pressedButtons.html"
source_sha256: 417a8ffe61534f13d68155d60cd789512566db0079818feed479a8e3245db7ef
---

# [MouseEventBase<T0>](UIElements.MouseEventBase_1.md).pressedButtons

## Declaration

```csharp
public int pressedButtons;
```

### Description

A bitmask that describes the currently pressed buttons.

Pressing a mouse button sets a bit; releasing the button clears it. The left mouse button sets/clears Bit 0. The right mouse button sets/clears Bit 1. The middle mouse button sets/clears Bit 2. Additional buttons set/clear other bits.
