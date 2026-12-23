---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPointerEvent-pressedButtons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPointerEvent-pressedButtons.html"
source_sha256: 8e2a9aee8f68a7bace321d0aefe85cd6f83209720eefe289aa305da5a4d8558f
---

# [IPointerEvent](UIElements.IPointerEvent.md).pressedButtons

## Declaration

```csharp
public int pressedButtons;
```

### Description

Gets a bitmask that describes the buttons that are currently pressed.

Pressing a mouse button sets a bit. Releasing the button clears the bit. The left mouse button sets/clears Bit 0.
The right mouse button and pen barrel button set/clear Bit 1. The middle mouse button sets/clears Bit 2.
The pen eraser sets/clears Bit 5. Additional buttons set/clear other bits.
