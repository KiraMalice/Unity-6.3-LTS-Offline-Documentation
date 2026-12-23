---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA-inputSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA-inputSource.html"
source_sha256: 33d605a57db11257e370274342599df0053c34c9f31283c7316b0ade3fe6e2df
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).inputSource

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static PlayerSettings.WSAInputSource inputSource;
```

### Description

The [input source type](PlayerSettings.WSAInputSource.md) for mouse, pen, and touch input events in a XAML app.

In the Editor, Unity displays this under **Misc** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).   
**Note**: This option is only applicable to XAML applications that use the SwapChainPanel; XAML applications that use D3D only support the [CoreWindow](PlayerSettings.WSAInputSource.CoreWindow.md) input source.
