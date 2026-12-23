---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSAApplicationShowName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSAApplicationShowName.html"
source_sha256: 3147859ce6cc26aeb95833daf2d841417eb4616e6548bada8074dcc9d1f1c8d0
---

# WSAApplicationShowName

enumeration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Options for which [tile types](PlayerSettings.WSAImageType.md) to display the application name on.

Tiles you exclude using the property do not display the application name and only display the logo image. There are no options that include the [small](PlayerSettings.WSAImageType.UWPSquare71x71Logo.md) tile size because this size can't display the application name.  
**Note:** If you do not set logo images for the corresponding tiles ([medium](PlayerSettings.WSAImageType.UWPSquare150x150Logo.md), [large](PlayerSettings.WSAImageType.UWPSquare310x310Logo.md), and [wide](PlayerSettings.WSAImageType.UWPWide310x150Logo.md)), the platform ignores the tiles and does not display the application name.
**Important:** Unity writes these settings to the package manifest when it builds Universal Windows Platform for the first time. Building into an existing Universal Windows Platform build folder does not update the package manifest and does not apply any changes.
Additional resources: [tileShowName](PlayerSettings.WSA-tileShowName.md)

### Properties

| Property | Description |
| --- | --- |
| [NotSet](PlayerSettings.WSAApplicationShowName.NotSet.md) | Indicates that you have not set the application name and to use the default Universal Windows Platform behavior. |
| [AllLogos](PlayerSettings.WSAApplicationShowName.AllLogos.md) | Displays the application name on all tile sizes. |
| [NoLogos](PlayerSettings.WSAApplicationShowName.NoLogos.md) | Doesn't display the application name on any tile size. |
| [StandardLogoOnly](PlayerSettings.WSAApplicationShowName.StandardLogoOnly.md) | Displays the application name for medium and large tiles. |
| [WideLogoOnly](PlayerSettings.WSAApplicationShowName.WideLogoOnly.md) | Displays the application name for the wide tiles. |
