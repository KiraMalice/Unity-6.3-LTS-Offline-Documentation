---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSAInputSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSAInputSource.html"
source_sha256: ce6135e003affc867d89c377ce6fd37443dd9abd9593a744ee06ea147e287e09
---

# WSAInputSource

enumeration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Options for the input source from which a XAML application can receive pointer input events.

To receive input, Universal Windows Platform applications subscribe to various events, and with XAML builds you can register input events for alternative sources via the SwapChainPanel API. This only applies to mouse, pen, and touch events. Universal Windows Platform applications always take keyboard input from CoreWindow.  
**Note**: These options are only applicable to XAML applications that use the SwapChainPanel; XAML applications that use D3D only support the [CoreWindow](PlayerSettings.WSAInputSource.CoreWindow.md) input source. For more information, see [Microsoft's documentation](https://docs.microsoft.com/en-us/uwp/api/Windows.UI.Xaml.Controls.SwapChainPanel).

### Properties

| Property | Description |
| --- | --- |
| [CoreWindow](PlayerSettings.WSAInputSource.CoreWindow.md) | Indicates that pointer input comes from CoreWindow. This is the default option. |
| [IndependentInputSource](PlayerSettings.WSAInputSource.IndependentInputSource.md) | Indicates that pointer input comes from SwapChainPanel's core input object. |
| [SwapChainPanel](PlayerSettings.WSAInputSource.SwapChainPanel.md) | Indicates that pointer input comes from the SwapChainPanel. |
