---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-inputFieldAppearance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-inputFieldAppearance.html"
source_sha256: 4c7a7f7ebd33fcdb1799cee99cc7141b8aeaabcab5b917c7e856311740263ce8
---

# [TouchScreenKeyboard](TouchScreenKeyboard.md).inputFieldAppearance

## Declaration

```csharp
public static TouchScreenKeyboard.InputFieldAppearance inputFieldAppearance;
```

### Description

Returns the current visibility status of the on-screen keyboard's input field. (Read Only)

The input field can be always visible, always hidden, or customizable. If the input field is customizable, you can use [TouchScreenKeyboard.hideInput](TouchScreenKeyboard-hideInput.md) to customize the visibility of the input field based on the requirement of your application.  
  
**Note:** On Android, if your application uses the GameActivity application entry point, the input field of the on-screen keyboard is always hidden. This is because GameActivity uses Android's [GameTextInput](https://developer.android.com/games/agdk/add-support-for-text-input) library which always keeps the input field hidden, with no option to make it visible.
