---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyleState-scaledBackgrounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyleState-scaledBackgrounds.html"
source_sha256: 1eb53e1e0d2fe36de5588f91bc8211edf0cebba9faa27cab74aeb45e9f7663af
---

# [GUIStyleState](GUIStyleState.md).scaledBackgrounds

## Declaration

```csharp
public Texture2D[] scaledBackgrounds;
```

### Description

Background images used by this state when on a high-resolution screen. It should either be left empty, or contain a single image that is exactly twice the resolution of [background](GUIStyleState-background.md). This is only used by the editor. The field is not copied to player data, and is not accessible from player code.

Additional resources: [EditorGUIUtility.pixelsPerPoint](EditorGUIUtility-pixelsPerPoint.md).
