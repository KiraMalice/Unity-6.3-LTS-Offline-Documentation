---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IMouseEvent-pressedButtons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IMouseEvent-pressedButtons.html"
source_sha256: 1cb9dae293fbb0185c51f88953a01ae269a88ee883e9146c4372977f4c37d2b4
---

# [IMouseEvent](UIElements.IMouseEvent.md).pressedButtons

## Declaration

```csharp
public int pressedButtons;
```

### Description

A bitmask that describes the currently pressed buttons.

Pressing a mouse button sets a bit; releasing the button clears it. The left mouse button sets/clears Bit 0. The right mouse button sets/clears Bit 1. The middle mouse button sets/clears Bit 2. Additional buttons set/clear other bits.
