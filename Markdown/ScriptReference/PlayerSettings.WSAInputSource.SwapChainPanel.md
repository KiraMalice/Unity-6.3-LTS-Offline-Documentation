---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSAInputSource.SwapChainPanel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSAInputSource.SwapChainPanel.html"
source_sha256: e1f2bb2b0314e2ec7a5a6c522bdf96b3029e3d7f18c30802f457c28e8b2b3152
---

# [PlayerSettings.WSAInputSource](PlayerSettings.WSAInputSource.md).SwapChainPanel

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Indicates that pointer input comes from the SwapChainPanel.

With this option, in a XAML application, Unity's UI thread receives all mouse, pen, and touch events that occur within the SwapChainPanel; Unity does not receive input that occurs outside the SwapChainPanel. This input method is useful when Unity does not occupy the entire window and there are other XAML elements present. In such a case, using this option separates input events to XAML and Unity so they don't interfere with each other.   
Unlike [IndependentInputSource](PlayerSettings.WSAInputSource.IndependentInputSource.md), this option still uses the UI thread to process events.  
**Note**: D3D applications do not support this option.PlayerSettings.WSASupportedFileType.mem.xml.
