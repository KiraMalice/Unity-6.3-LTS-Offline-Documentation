---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-compositionString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-compositionString.html"
source_sha256: 9f7809dc8763a8f66129b3e350d9a0848ba010fe00eae0971d12074c5b3db49d
---

# [Input](Input.md).compositionString

## Declaration

```csharp
public static string compositionString;
```

### Description

The current IME composition string being typed by the user.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
In some languages such as Chinese, Japanese or Korean, text is input by typing multiple keys to generate
one or multiple characters. These characters are visually composed on the screen as the user types.
When using Unity's built in GUI system for text input, Unity will take care of displaying the composition
strings as the users types. If you want to implement your own GUI, however, you need to take care of
displaying the string at the current cursor position. The composition string is only updated when IME
compositing is used. See [Input.imeCompositionMode](Input-imeCompositionMode.md) for more info.
Additional resources: [Input.imeCompositionMode](Input-imeCompositionMode.md), [Input.compositionCursorPos](Input-compositionCursorPos.md).
