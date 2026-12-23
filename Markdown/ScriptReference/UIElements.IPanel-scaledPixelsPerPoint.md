---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPanel-scaledPixelsPerPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPanel-scaledPixelsPerPoint.html"
source_sha256: cfa81118935f439e868936986d6c5542d8749c16d2889bca6046668be892d213
---

# [IPanel](UIElements.IPanel.md).scaledPixelsPerPoint

## Declaration

```csharp
public float scaledPixelsPerPoint;
```

### Description

Gives the current scaled pixels per point value of the panel.

Return the resulting scaling that considers all effective inputs like the screen scaling factor from the operating system and the customizable scaling factor.
The screen scaling factor could be overriden in the editor settings by the user and is not available in the player.
The customizable scaling factor is set in the panel settings for runtime UI and always set to 1 in the editor.
