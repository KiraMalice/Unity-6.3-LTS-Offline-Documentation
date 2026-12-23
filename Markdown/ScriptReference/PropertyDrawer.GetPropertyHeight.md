---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyDrawer.GetPropertyHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyDrawer.GetPropertyHeight.html"
source_sha256: 056075cda8145dc92d498c3e85ddd06e0457e97464453098f3dc6eb5b1c7432c
---

# [PropertyDrawer](PropertyDrawer.md).GetPropertyHeight

## Declaration

```csharp
public float GetPropertyHeight(SerializedProperty property,
GUIContent label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The SerializedProperty to make the custom GUI for. |
| label | The label of this property. |

### Returns

**float**
The height in pixels.

### Description

Override this method to specify how tall the GUI for this field is in pixels.

The default is one line high.
