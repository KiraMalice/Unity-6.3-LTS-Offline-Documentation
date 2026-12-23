---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-imeCompositionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-imeCompositionMode.html"
source_sha256: e9e0ba10bc816de21725020db2990c604a4f55e49caf49adfdb3b2bd74e95c3b
---

# [Input](Input.md).imeCompositionMode

## Declaration

```csharp
public static IMECompositionMode imeCompositionMode;
```

### Description

Controls enabling and disabling of IME input composition.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Some languages use complex input methods which involve opening windows to insert characters.
Typically, this is not desirable while playing a game, as games may just interpret key strokes
as game input, not as text. By default, Unity will enable IME composition when in text fields,
and disable it otherwise. However, when you want to implement your own input GUI, you may want
to have control over this yourself, which is possible using the imeCompositionMode property. Set
it to `Auto` for the default behavior, or `On` or `Off` to explicitly enable or disable IME
composition.
