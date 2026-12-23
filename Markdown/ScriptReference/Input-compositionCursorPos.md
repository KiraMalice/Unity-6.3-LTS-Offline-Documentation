---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-compositionCursorPos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-compositionCursorPos.html"
source_sha256: 4dcdbba591ad5cc5021e9d7fb18cfc50b6402d59de9ef29a69e89f81e7c35616
---

# [Input](Input.md).compositionCursorPos

## Declaration

```csharp
public static Vector2 compositionCursorPos;
```

### Description

The current text input position used by IMEs to open windows.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Some language IMEs such as Japanese will open windows while the user is typing text, to aid the user
in picking the correct input strings. These windows are expected to pop up at the current cursor position,
so the IME needs to know where input is displayed. When using Unity's built in GUI system for text input,
Unity will take care of setting the cursor position for the IME. However, if you wish to implement your
own GUI for text input, you need to set this to the current text input position for IME windows to
show up correctly.
Additional resources: [Input.imeCompositionMode](Input-imeCompositionMode.md), [Input.compositionString](Input-compositionString.md).
