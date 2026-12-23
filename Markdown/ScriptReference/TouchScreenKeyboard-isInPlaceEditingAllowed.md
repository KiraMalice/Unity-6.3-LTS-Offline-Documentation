---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-isInPlaceEditingAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-isInPlaceEditingAllowed.html"
source_sha256: a5ed8feb0e56249be671e82efae72ba1605a272040fc69c2367e9ccbc0c73469
---

# [TouchScreenKeyboard](TouchScreenKeyboard.md).isInPlaceEditingAllowed

## Declaration

```csharp
public static bool isInPlaceEditingAllowed;
```

### Returns

**bool**
Returns true when you are able to select and modify the input field, returns false otherwise.

### Description

Checks if the text within an input field can be selected and modified while [TouchScreenKeyboard](TouchScreenKeyboard.md) is open.

Usually, when [TouchScreenKeyboard](TouchScreenKeyboard.md) is open, the text within an input field cannot be selected and modified. For example, copy and paste is disabled. For Windows Store Apps on some devices, it is still possible to select and edit text when the on-screen keyboard is active.
