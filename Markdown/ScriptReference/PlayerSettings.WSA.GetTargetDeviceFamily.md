---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.GetTargetDeviceFamily.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.GetTargetDeviceFamily.html"
source_sha256: 7fb34c7a33f32409496f830000d8dcd53909b8795ffd2ac4b4aaa03588f980a6
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).GetTargetDeviceFamily

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetTargetDeviceFamily(PlayerSettings.WSATargetFamily family);
```

### Parameters

| Parameter | Description |
| --- | --- |
| family | [Device Family type](PlayerSettings.WSATargetFamily.md) to check. |

### Returns

**bool**
Returns true if the project targets the device family. Otherwise, returns false.

### Description

Checks if your project targets the specified [device family](PlayerSettings.WSATargetFamily.md).

In the Editor, Unity displays this as a list of checkboxes under **Supported Device Families** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md). If you do not indicate that your Universal Windows Platform application supports any device family type, it defaults to the Windows.Universal family.  
**Important:** Unity writes these settings to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.
