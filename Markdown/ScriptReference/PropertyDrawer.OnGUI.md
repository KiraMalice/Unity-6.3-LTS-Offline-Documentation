---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyDrawer.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyDrawer.OnGUI.html"
source_sha256: f8e073e55d292a5a952237c4df07c381e6cffad763b4f74aca9b0a8f48113f11
---

# [PropertyDrawer](PropertyDrawer.md).OnGUI

## Declaration

```csharp
public void OnGUI(Rect position,
SerializedProperty property,
GUIContent label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the property GUI. |
| property | The SerializedProperty to make the custom GUI for. |
| label | The label of this property. |

### Description

Override this method to make your own IMGUI based GUI for the property.
