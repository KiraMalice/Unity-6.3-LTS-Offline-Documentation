---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSnapSettings-snapEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSnapSettings-snapEnabled.html"
source_sha256: 1a1ad16ef5d05dfbb49e231e579d8a2069223e24ed4cb382615ae30db4d880a0
---

# [EditorSnapSettings](EditorSnapSettings.md).snapEnabled

## Declaration

```csharp
public static bool snapEnabled;
```

### Description

Gets or sets whether snapping is enabled.

Enable to quantize built-in Scene view Transform tools, such as Move, Rotate, Scale, Transform, and Rect, to rounded values when they are manipulated.   
  
The translate handle snaps to the nearest point on the [SceneView](SceneView.md) grid when the Tool Handle Rotation is set to \*\*Global\*\*. In all other cases, the Increment Snapping values are applied.
