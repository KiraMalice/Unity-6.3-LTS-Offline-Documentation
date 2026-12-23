---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-eatKeyPressOnTextFieldFocus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-eatKeyPressOnTextFieldFocus.html"
source_sha256: 455f181e793bf16ea8d058035beb4b92717337b465fef813943f27a25506bcde
---

**Method group is Obsolete**

# [Input](Input.md).eatKeyPressOnTextFieldFocus

## Declaration

```csharp
Obsolete 

public static bool eatKeyPressOnTextFieldFocus;
```

### Description

Property indicating whether keypresses are eaten by a textinput if it has focus (default true).

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
This will avoid keypresses seeping through to the underlying gameview.
This property must be set to false for anyKey or GetKey to work while a textfield has focus.
IME input in the macOS web plugin is disabled when this is set to false.
