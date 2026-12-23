---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-editingTextField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-editingTextField.html"
source_sha256: 243bf8ca29597be7ee54157fd167439eb138712f9175a1ed4d68c8091d3efcae
---

# [EditorGUIUtility](EditorGUIUtility.md).editingTextField

## Declaration

```csharp
public static bool editingTextField;
```

### Description

Is a text field currently editing text?

In Editor GUI, text fields can have focus without the text being edited. For example you may switch focus between text fields or other controls by using the up and down arrow keys. Once you click inside the text field, editing of the text itself begins and the arrow keys are then used to navigate the text content. [editingTextField](EditorGUIUtility-editingTextField.md) is true when a text field is in this text editing mode.
