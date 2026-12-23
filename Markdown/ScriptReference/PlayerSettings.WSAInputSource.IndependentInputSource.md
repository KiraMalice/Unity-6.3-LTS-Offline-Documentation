---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSAInputSource.IndependentInputSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSAInputSource.IndependentInputSource.html"
source_sha256: 729f61dff7183e948bceed0bac3e6da8d179fef2ff24396f3dce083834252a2f
---

# [PlayerSettings.WSAInputSource](PlayerSettings.WSAInputSource.md).IndependentInputSource

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Indicates that pointer input comes from SwapChainPanel's core input object.

With this option, in a XAML application, the Unity thread receives all mouse, pen, and touch events that occur within the SwapChainPanel. Unity does not receive input that occurs outside the SwapChainPanel. This input method is useful when Unity does not occupy the entire window and there are other XAML elements present. In such a case, using this option separates input events to XAML and Unity so they don't interfere with each other.   
Unlike [SwapChainPanel](PlayerSettings.WSAInputSource.SwapChainPanel.md), this option causes the Unity thread to process events instead of the UI thread.  
**Note**: D3D applications do not support this option.
