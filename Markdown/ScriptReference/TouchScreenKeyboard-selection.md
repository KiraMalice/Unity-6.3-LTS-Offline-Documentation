---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-selection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-selection.html"
source_sha256: 82c63b57505c6f1292e369165b67af52cbeca5aaa53b92b89e5c5cb3bcd922a5
---

# [TouchScreenKeyboard](TouchScreenKeyboard.md).selection

## Declaration

```csharp
public RangeInt selection;
```

### Description

Gets or sets the character range of the selected text within the string currently being edited.

For example: if the keyboard is editing a [text](TouchScreenKeyboard-text.md) "abcdef" and the "cde" substring is selected, the return value is a [RangeInt](RangeInt.md) with the [RangeInt.start](RangeInt-start.md) value set to 2 and a [RangeInt.length](RangeInt-length.md) value of 3. Similarly, setting selection to a [RangeInt](RangeInt.md) with the [RangeInt.start](RangeInt-start.md) value set to 2 and a [RangeInt.length](RangeInt-length.md) value of 3 will select "cde" of the string "abcdef".  
  
If the caret is between two characters and no text is selected, then the [RangeInt.length](RangeInt-length.md) property is 0.  
  
This always returns an empty range (start 0, length 0) if [canGetSelection](TouchScreenKeyboard-canGetSelection.md) is false.
