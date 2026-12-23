---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.SetCapability.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.SetCapability.html"
source_sha256: a367bc7b59478892742b7fd3f79bc864bdccf0d280f03d77aff804583ab0658c
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).SetCapability

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetCapability(PlayerSettings.WSACapability capability,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| capability | [UWP Capability type](PlayerSettings.WSACapability.md) to change. |
| value | True to include the Capability in the UWP build or false to remove it. |

### Description

Includes or removes the specified [UWP Capability](PlayerSettings.WSACapability.md) in the Universal Windows Platform build.

In the Editor, Unity displays this as a list of checkboxes under **Capabilities** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).  
**Important:** Unity writes these settings to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.
