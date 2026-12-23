---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.html"
source_sha256: c74f813b3c5f56b89648f2ef77a079b1a73de734cda6948c6df192761ea5d38c
---

# WSA

class in
UnityEditor

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Provides access to Microsoft Store App-specific player settings.

You can use these properties and methods to programmatically access [Universal Windows Platform-specific build settings](../Manual/class-PlayerSettingsWSA.md#Publishing.html).

### Static Properties

| Property | Description |
| --- | --- |
| [applicationDescription](PlayerSettings.WSA-applicationDescription.md) | The description text that the Microsoft Store displays with your application. |
| [certificateIssuer](PlayerSettings.WSA-certificateIssuer.md) | The certificate issuer for the current Universal Windows Platform certificate. |
| [certificateNotAfter](PlayerSettings.WSA-certificateNotAfter.md) | The expiration date for the current Universal Windows Platform certificate. |
| [certificatePath](PlayerSettings.WSA-certificatePath.md) | The file path for the current Universal Windows Platform certificate. |
| [certificateSubject](PlayerSettings.WSA-certificateSubject.md) | The subject for the current Universal Windows Platform certificate. |
| [defaultTileSize](PlayerSettings.WSA-defaultTileSize.md) | The tile size type to use as the default size for the application's tile. |
| [inputSource](PlayerSettings.WSA-inputSource.md) | The input source type for mouse, pen, and touch input events in a XAML app. |
| [largeTileShowName](PlayerSettings.WSA-largeTileShowName.md) | The application name to display on the Large Tile. |
| [lastRequiredScene](PlayerSettings.WSA-lastRequiredScene.md) | The scene index number from the Scenes in Build list for the last scene that must be present in a Streaming Install build. |
| [mediumTileShowName](PlayerSettings.WSA-mediumTileShowName.md) | The application name to display on the Medium Tile. |
| [packageName](PlayerSettings.WSA-packageName.md) | The name of the Universal Windows Platform application package to install on the device. |
| [packageVersion](PlayerSettings.WSA-packageVersion.md) | The version of the Universal Windows Platform application package to install on the device. |
| [splashScreenBackgroundColor](PlayerSettings.WSA-splashScreenBackgroundColor.md) | The Override background color for the Unity splash screen. |
| [supportStreamingInstall](PlayerSettings.WSA-supportStreamingInstall.md) | Indicates whether you can launch the Universal Windows Platform application package before installation is complete. |
| [syncCapabilities](PlayerSettings.WSA-syncCapabilities.md) | Sync the Capabilities set in the Unity Editor to the AppXManifest |
| [tileBackgroundColor](PlayerSettings.WSA-tileBackgroundColor.md) | The background color to use the application's tiles. |
| [tileForegroundText](PlayerSettings.WSA-tileForegroundText.md) | The color style to use for the title text within the application's tile. |
| [tileShortName](PlayerSettings.WSA-tileShortName.md) | An alternative, shorter title name to display in the application's tile. |
| [tileShowName](PlayerSettings.WSA-tileShowName.md) | Indicates which tiles display the application's display name. |
| [transparentSwapchain](PlayerSettings.WSA-transparentSwapchain.md) | Sets AlphaMode on the swap chain to DXGI\_ALPHA\_MODE\_PREMULTIPLIED. |
| [vcxProjDefaultLanguage](PlayerSettings.WSA-vcxProjDefaultLanguage.md) | Sets the XML <defaultLanguage> value specified in the generated Visual Studio project file (.vcxproj). Applies only to the initial file generation, preexisting files will not be modified. When empty 'en-US' will be used.Only applies to the UWP platform. |
| [wideTileShowName](PlayerSettings.WSA-wideTileShowName.md) | Indicates whether to display the application name on the wide tile. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetCapability](PlayerSettings.WSA.GetCapability.md) | Checks if the your project sets the specified UWP Capability. |
| [GetTargetDeviceFamily](PlayerSettings.WSA.GetTargetDeviceFamily.md) | Checks if your project targets the specified device family. |
| [GetVisualAssetsImage](PlayerSettings.WSA.GetVisualAssetsImage.md) | Retrieves the Asset path for the image you set as the Universal Windows Platform package logo. |
| [SetCapability](PlayerSettings.WSA.SetCapability.md) | Includes or removes the specified UWP Capability in the Universal Windows Platform build. |
| [SetCertificate](PlayerSettings.WSA.SetCertificate.md) | Sets the certificate to use to sign the Universal Windows Platform application package. |
| [SetTargetDeviceFamily](PlayerSettings.WSA.SetTargetDeviceFamily.md) | Adds or removes the specified UWP device family from the list of device families the Universal Windows Platform application build supports. |
| [SetVisualAssetsImage](PlayerSettings.WSA.SetVisualAssetsImage.md) | Sets the image to use as the Universal Windows Platform package logo. |
