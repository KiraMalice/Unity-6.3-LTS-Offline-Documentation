---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSATargetFamily.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSATargetFamily.html"
source_sha256: 3f810ad82b41332c956dbaa467f85d49b1e2778e4f2835c5d54ca6489d897fb0
---

# WSATargetFamily

enumeration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Options for the set of Universal Windows Platform device families your application can directly support.

A device family identifies the APIs, system characteristics, and behaviors across a class of devices. It also determines the set of devices on which users can install your application from the Microsoft Store. By default, your application targets the Universal device family. To do this, Microsoft Visual Studio sets Windows.Universal for TargetDeviceFamily.  
 For more information, see [Microsoft’s Device families overview](https://docs.microsoft.com/en-ca/uwp/extension-sdks/device-families-overview).  
**Important:** Unity writes target families to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.

### Properties

| Property | Description |
| --- | --- |
| [Desktop](PlayerSettings.WSATargetFamily.Desktop.md) | Targets a device family that includes Desktop PCs, laptops, and tablet devices. |
| [Mobile](PlayerSettings.WSATargetFamily.Mobile.md) | Targets a device family that includes smartphone devices. |
| [Xbox](PlayerSettings.WSATargetFamily.Xbox.md) | Targets a device family that includes Xbox consoles. |
| [Holographic](PlayerSettings.WSATargetFamily.Holographic.md) | Targets a device family that includes HoloLens devices. |
| [Team](PlayerSettings.WSATargetFamily.Team.md) | Targets a device family that includes the Surface Hub. |
| [IoT](PlayerSettings.WSATargetFamily.IoT.md) | Targets a device family that includes Internet-of-Things (IoT) devices. |
| [IoTHeadless](PlayerSettings.WSATargetFamily.IoTHeadless.md) | Targets a device family that includes Internet-of-Things (IoT) devices without any UI. |
