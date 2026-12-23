---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetRectAfterLabelWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetRectAfterLabelWidth.html"
source_sha256: 29becea2cb09f04e5aec0c40ec44d0cfe481c9ed83c314cff33d760bdcc0d675
---

# [MaterialEditor](MaterialEditor.md).GetRectAfterLabelWidth

## Declaration

```csharp
public static Rect GetRectAfterLabelWidth(Rect r);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Line Rect. |

### Returns

**Rect**
A sub rect of the input Rect.

### Description

Utility method for GUI layouting ShaderGUI. This is the rect after the label which can be used for multiple properties. The input rect can be fetched by calling: EditorGUILayout.GetControlRect.
