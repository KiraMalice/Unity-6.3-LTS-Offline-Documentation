---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightEditor.Settings.DrawCookieProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightEditor.Settings.DrawCookieProperty.html"
source_sha256: 4ea5710777970244ce9bb66b79ac8bb49a4904ca0ce6aba01f462492bc5dc5db
---

# [LightEditor.Settings](LightEditor.Settings.md).DrawCookieProperty

## Declaration

```csharp
public void DrawCookieProperty(SerializedProperty cookieProperty,
GUIContent content,
LightType cookieLightType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cookieProperty | The [SerializedProperty](SerializedProperty.md) that the cookie widget displays and can assign to. |
| content | A new [GUIContent](GUIContent.md) to display in front of the object picker. Use this to display a label. |
| cookieLightType | The [LightType](LightType.md) to use for this widget. |

### Description

Draws a [LightEditor](LightEditor.md) cookie widget.
