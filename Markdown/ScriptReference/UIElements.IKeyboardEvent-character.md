---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IKeyboardEvent-character.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IKeyboardEvent-character.html"
source_sha256: 5321aa64fc13d45b1c6dd78c3c5d5d33fd5760216255731b5fb277ef63e25a54
---

# [IKeyboardEvent](UIElements.IKeyboardEvent.md).character

## Declaration

```csharp
public char character;
```

### Description

Gets the character entered.

This is the character entered when a key is pressed, taking into account the current keyboard layout. For example,
pressing the "A" key causes this property to return either "a" or "A", depending on whether the Shift
key is pressed at the time. The Shift key itself does not produce a character. When pressed, it returns
an empty string.
