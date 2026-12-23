---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSAImageScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSAImageScale.html"
source_sha256: 8a7beafadda36e49c7b232824f80b91375e4ad8fab33349b5f6af3f6025eff26
---

# WSAImageScale

enumeration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Options for the set of sizing values to apply to the Universal Windows Platform logo and icon images. These options specify variations for different screen sizes and resolutions.

A Universal Windows Platform application must specify [icon and logo images](PlayerSettings.WSAImageType.md) as part of the package before you can submit it to the Microsoft Store. Since these images are bitmaps, they do not scale well on different display types. Because of this, applications should include different versions of these images at different scales and sizes so the icon/logo always displays correctly. Unity exposes two sets of sizing values to use:

- Scaling values: Indicates that an image asset is scaled by a certain factor from the base image size.
- Target size: Indicates that the application icon is for a specific pixel size. This is only applicable for the Square44x44Logo type.

Target size assets are for surfaces that don't use the scaling plateau system:

- Start jump list (desktop).
- Start in the lower corner of the tile (desktop).
- Shortcuts (desktop).
- Control Panel (desktop).

For information on Universal Windows Platform application icons and logos, see [Microsoft's documentation](https://docs.microsoft.com/en-us/windows/uwp/design/style/app-icons-and-logos).   
**Important:** Unity writes image types to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.

### Properties

| Property | Description |
| --- | --- |
| [\_100](PlayerSettings.WSAImageScale.100.md) | Uses a scale factor of 100%. |
| [\_125](PlayerSettings.WSAImageScale.125.md) | Uses a scale factor of 125%. |
| [\_150](PlayerSettings.WSAImageScale.150.md) | Uses a scale factor of 150%. |
| [\_200](PlayerSettings.WSAImageScale.200.md) | Uses a scale factor of 200%. |
| [\_400](PlayerSettings.WSAImageScale.400.md) | Uses a scale factor of 400%. |
| [Target16](PlayerSettings.WSAImageScale.Target16.md) | Targets a size of 16x16 pixels. |
| [Target24](PlayerSettings.WSAImageScale.Target24.md) | Targets a size of 24x24 pixels. |
| [Target32](PlayerSettings.WSAImageScale.Target32.md) | Targets a size of 32x32 pixels. |
| [Target48](PlayerSettings.WSAImageScale.Target48.md) | Targets a size of 48x48 pixels. |
| [Target256](PlayerSettings.WSAImageScale.Target256.md) | Targets a size of 256x256 pixels. |
