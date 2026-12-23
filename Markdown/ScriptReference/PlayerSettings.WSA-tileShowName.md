---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA-tileShowName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA-tileShowName.html"
source_sha256: d60cc3335ea26bd42c1fbc2240907fd96a8db69a8ad34438860e835bb5507dc0
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).tileShowName

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static PlayerSettings.WSAApplicationShowName tileShowName;
```

### Description

Indicates which [tiles](PlayerSettings.WSAApplicationShowName.md) display the application's display name.

In the Editor, Unity displays this as a list of checkboxes under **Tile section** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).  
  
**Note:** If you do not set logo images for the corresponding tiles ([medium](PlayerSettings.WSAImageType.UWPSquare150x150Logo.md), [large](PlayerSettings.WSAImageType.UWPSquare310x310Logo.md), and [wide](PlayerSettings.WSAImageType.UWPWide310x150Logo.md)), the platform ignores the tiles and does not display the application name.
Additional resources: [mediumTileShowName](PlayerSettings.WSA-mediumTileShowName.md), [largeTileShowName](PlayerSettings.WSA-largeTileShowName.md), [wideTileShowName](PlayerSettings.WSA-wideTileShowName.md).
