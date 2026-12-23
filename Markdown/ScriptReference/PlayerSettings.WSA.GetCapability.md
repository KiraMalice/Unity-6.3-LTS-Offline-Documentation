---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.GetCapability.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.GetCapability.html"
source_sha256: 3d2f92716fad356f984fd0f5ca04870d18c587e1295b683b63ecffbfe9ed7edc
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).GetCapability

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetCapability(PlayerSettings.WSACapability capability);
```

### Parameters

| Parameter | Description |
| --- | --- |
| capability | [UWP Capability type](PlayerSettings.WSACapability.md) to check. |

### Returns

**bool**
Returns true if your project sets the specified capability. Otherwise, returns false.

### Description

Checks if the your project sets the specified [UWP Capability](PlayerSettings.WSACapability.md).

In the Editor, Unity displays this as a list of checkboxes under **Capabilities** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).  
**Important:** Unity writes these settings to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.
