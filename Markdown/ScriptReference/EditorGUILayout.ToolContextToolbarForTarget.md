---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.ToolContextToolbarForTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.ToolContextToolbarForTarget.html"
source_sha256: 0b9bed4aafbb07c50710fbb657f7c695c65c8e3ba7f4db2964211484aa9ee306
---

# [EditorGUILayout](EditorGUILayout.md).ToolContextToolbarForTarget

## Declaration

```csharp
public static void ToolContextToolbarForTarget(GUIContent content,
Object target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | An optional prefix label. Pass null to omit the label. |
| target | The target object. This may be either a [Component](Component.md) or an [Editor](Editor.md). |

### Description

Makes a toolbar populated with the collection of [EditorToolContext](EditorTools.EditorToolContext.md) that match the EditorToolContextAttribute.targetType of the target object.
