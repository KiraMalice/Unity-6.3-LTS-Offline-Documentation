---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.KeyboardEventBase_1-character.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.KeyboardEventBase_1-character.html"
source_sha256: aa2d20b4f943e8e12020bfea1c6482bf6cbaddc3631dbe535a73f531d7e09dba
---

# [KeyboardEventBase<T0>](UIElements.KeyboardEventBase_1.md).character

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
