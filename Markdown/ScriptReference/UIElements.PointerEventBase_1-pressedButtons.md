---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerEventBase_1-pressedButtons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerEventBase_1-pressedButtons.html"
source_sha256: 1525cd0ad2e61632be69955953348c2b2fac9b4d0504047e20a8181a5afc141f
---

# [PointerEventBase<T0>](UIElements.PointerEventBase_1.md).pressedButtons

## Declaration

```csharp
public int pressedButtons;
```

### Description

Gets a bitmask that describes the buttons that are currently pressed.

Pressing a mouse button sets a bit. Releasing the button clears the bit. The left mouse button sets/clears Bit 0.
The right mouse button sets/clears Bit 1. The middle mouse button sets/clears Bit 2. Additional buttons set/clear
other bits.
