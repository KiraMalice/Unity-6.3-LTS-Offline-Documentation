---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-hideInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-hideInput.html"
source_sha256: a1fbfcc7cef31783e81a8fe89d84a675874f3c8aedcbb9db2127dab815eb8f97
---

# [TouchScreenKeyboard](TouchScreenKeyboard.md).hideInput

## Declaration

```csharp
public static bool hideInput;
```

### Description

Will text input field above the keyboard be hidden when the keyboard is on screen?

This property is applicable for single line
text fields that have assigned keyboard with alphanumeric keys.
When TouchScreenKeyboard.hideInputs is set to true, the only type of keyboard that can be opened is [TouchScreenKeyboardType.Default](TouchScreenKeyboardType.Default.md). This type of keyboard will be opened even if other types are specified to be opened.  
  
  
**Android:** There is no reliable way of hiding input field. Unity provides this property which, when you enable it, renders the input field outside of the screen. This gives the illusion of a hidden input field.
