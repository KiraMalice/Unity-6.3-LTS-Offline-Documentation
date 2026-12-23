---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.SetTargetDeviceFamily.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.SetTargetDeviceFamily.html"
source_sha256: abc4e63d02ab07731367a74cc22f706f206df9b9f7eb88dce950613a7b21deaa
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).SetTargetDeviceFamily

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetTargetDeviceFamily(PlayerSettings.WSATargetFamily family,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| family | [Device Family type](PlayerSettings.WSATargetFamily.md) to change. |
| value | True to target the Device Family in the UWP build or false to remove it. |

### Description

Adds or removes the specified [UWP device family](PlayerSettings.WSATargetFamily.md) from the list of device families the Universal Windows Platform application build supports.

In the Editor, Unity displays this as a list of checkboxes under **Supported Device Families** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md). If you do not indicate that your Universal Windows Platform application supports any device family type, it defaults to the Windows.Universal family.  
**Important:** Unity writes these settings to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.
