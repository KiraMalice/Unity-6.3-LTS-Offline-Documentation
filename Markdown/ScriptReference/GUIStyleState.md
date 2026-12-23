---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyleState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyleState.html"
source_sha256: 792d058d8a9aefb908527289dc70b93bc3c331c517f6108da3072202fe59c818
---

# GUIStyleState

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

Specialized values for the given states used by [GUIStyle](GUIStyle.md) objects.

The GUIStyle contains all values for displaying GUI elements.

### Properties

| Property | Description |
| --- | --- |
| [background](GUIStyleState-background.md) | The background image used by GUI elements in this given state. |
| [scaledBackgrounds](GUIStyleState-scaledBackgrounds.md) | Background images used by this state when on a high-resolution screen. It should either be left empty, or contain a single image that is exactly twice the resolution of background. This is only used by the editor. The field is not copied to player data, and is not accessible from player code. |
| [textColor](GUIStyleState-textColor.md) | The text color used by GUI elements in this state. |
