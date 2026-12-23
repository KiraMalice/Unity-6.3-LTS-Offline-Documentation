---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSACapability.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSACapability.html"
source_sha256: df3da11f89edb752c6a7f4bf005c27ff3ebb0fb7f03c06f5ebd3eca12a77e71e
---

# WSACapability

enumeration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Options for Universal Windows Platform application capabilities.

A Universal Windows Platform application must specify capabilities for the system resources and features it expects to use, such as access to the camera. Unity exposes a subset of these capabilities through Player Settings and automatically adds any set values to the generated package manifest file. For capability values that Unity doesn't expose, you can add them by editing the package manifest file. For information on Universal Windows Platform capabilities, refer to [Microsoft's documentation](https://docs.microsoft.com/en-us/windows/uwp/packaging/app-capability-declarations).  
  
**Important:** Unity writes application capabilities to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder doesn't update the package manifest and doesn't apply any changes.  
  
Use [PlayerSettings.WSA.SetCapability](PlayerSettings.WSA.SetCapability.md) to include or remove a capability in the UWP build and [PlayerSettings.WSA.GetCapability](PlayerSettings.WSA.GetCapability.md) to check whether a capability is set.

### Properties

| Property | Description |
| --- | --- |
| [EnterpriseAuthentication](PlayerSettings.WSACapability.EnterpriseAuthentication.md) | Allows your application to use Windows domain credentials to log into remote resources. |
| [InternetClient](PlayerSettings.WSACapability.InternetClient.md) | Allows your application to receive incoming data from the internet. |
| [InternetClientServer](PlayerSettings.WSACapability.InternetClientServer.md) | Allows your application to both send and receive internet data. |
| [MusicLibrary](PlayerSettings.WSACapability.MusicLibrary.md) | Allows your application to access files within the user's music library. |
| [PicturesLibrary](PlayerSettings.WSACapability.PicturesLibrary.md) | Allows your application to access files within the user's pictures library. |
| [PrivateNetworkClientServer](PlayerSettings.WSACapability.PrivateNetworkClientServer.md) | Allows your application to send and receive data on the local area network. |
| [RemovableStorage](PlayerSettings.WSACapability.RemovableStorage.md) | Allows your application to access files on removable storage, such as a USB drive or external hard drive. |
| [SharedUserCertificates](PlayerSettings.WSACapability.SharedUserCertificates.md) | Allows your application to add and access software and hardware-based certificates in the shared user data store. |
| [VideosLibrary](PlayerSettings.WSACapability.VideosLibrary.md) | Allows your application to access files with the user's video library. |
| [WebCam](PlayerSettings.WSACapability.WebCam.md) | Allows your application to access the video feed of built-in and external webcams. |
| [Proximity](PlayerSettings.WSACapability.Proximity.md) | Allows your application to initiate connections between multiple devices in close proximity to communicate with one another. |
| [Microphone](PlayerSettings.WSACapability.Microphone.md) | Allows your application to access the audio feed of microphones connected to the device. |
| [Location](PlayerSettings.WSACapability.Location.md) | Allows your application to access the device's location functionality if one is available. |
| [HumanInterfaceDevice](PlayerSettings.WSACapability.HumanInterfaceDevice.md) | Allows your application to interact with connected Human Interface Devices (HIDs). |
| [AllJoyn](PlayerSettings.WSACapability.AllJoyn.md) | Allows your application AllJoyn-enabled applications and devices on a network to discover and interact with each other. |
| [BlockedChatMessages](PlayerSettings.WSACapability.BlockedChatMessages.md) | Allows your application to access SMS and MMS messages that the Spam Filter blocks. |
| [Chat](PlayerSettings.WSACapability.Chat.md) | Allows your application to read and delete text messages, and store messages in the system data store. |
| [CodeGeneration](PlayerSettings.WSACapability.CodeGeneration.md) | Allows your application to access specific APIs that provide just-in-time compilation. |
| [Objects3D](PlayerSettings.WSACapability.Objects3D.md) | Allows your application to access files within the Windows 3D Object folder. |
| [PhoneCall](PlayerSettings.WSACapability.PhoneCall.md) | Allows your application to access all of the phone lines on the device and perform various functions. |
| [UserAccountInformation](PlayerSettings.WSACapability.UserAccountInformation.md) | Allows your application to access the end user's name and picture. |
| [VoipCall](PlayerSettings.WSACapability.VoipCall.md) | Allows your application to access voice over internet protocol (VoIP) calling APIs in the Windows.ApplicationModel.Calls namespace. |
| [Bluetooth](PlayerSettings.WSACapability.Bluetooth.md) | Allows your application to communicate with Bluetooth devices paired with the device. |
| [SpatialPerception](PlayerSettings.WSACapability.SpatialPerception.md) | Allows your application to access spatial mapping data through a mixed reality device. |
| [InputInjectionBrokered](PlayerSettings.WSACapability.InputInjectionBrokered.md) | Allows your application to inject various forms of input such as HID, touch, pen, keyboard, or mouse into the system programmatically. |
| [Appointments](PlayerSettings.WSACapability.Appointments.md) | Allows your application to access the end user's appointment store. |
| [BackgroundMediaPlayback](PlayerSettings.WSACapability.BackgroundMediaPlayback.md) | Allows your application to continue media playback while the application is in the background. |
| [Contacts](PlayerSettings.WSACapability.Contacts.md) | Allows your application limited access to an aggregated view of contacts from various contacts |
| [LowLevelDevices](PlayerSettings.WSACapability.LowLevelDevices.md) | Allows your application to access custom devices that meet Microsoft-set requirements. |
| [OfflineMapsManagement](PlayerSettings.WSACapability.OfflineMapsManagement.md) | Allows your application to access offline maps. |
| [PhoneCallHistoryPublic](PlayerSettings.WSACapability.PhoneCallHistoryPublic.md) | Allows your application to read cellular and some voice over internet protocol (VoIP) call history information on the device. |
| [PointOfService](PlayerSettings.WSACapability.PointOfService.md) | Allows your application to access APIs in the Windows.Devices.PointOfService namespace. |
| [RecordedCallsFolder](PlayerSettings.WSACapability.RecordedCallsFolder.md) | Allows your application to access the recorded calls folder. |
| [RemoteSystem](PlayerSettings.WSACapability.RemoteSystem.md) | Allows your application to access a list of devices associated with the user's Microsoft account. |
| [SystemManagement](PlayerSettings.WSACapability.SystemManagement.md) | Allows your application to use basic system administration privileges. This includes shutting down or rebooting the device and accessing the locale and time zone. |
| [UserDataTasks](PlayerSettings.WSACapability.UserDataTasks.md) | Allows your application to access the current state of the task settings. |
| [UserNotificationListener](PlayerSettings.WSACapability.UserNotificationListener.md) | Allows your application to access the current state of the notification settings. |
| [GazeInput](PlayerSettings.WSACapability.GazeInput.md) | Allows your application to detect where the user is looking when their device is connected to a compatible eye-tracking device. |
