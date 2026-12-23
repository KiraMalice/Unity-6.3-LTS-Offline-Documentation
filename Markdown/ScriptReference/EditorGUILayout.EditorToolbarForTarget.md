---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.EditorToolbarForTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.EditorToolbarForTarget.html"
source_sha256: a9b593d0b0c62dde91fff7ba96394f9058b613726d46b2ad671737bc9dcc138a
---

# [EditorGUILayout](EditorGUILayout.md).EditorToolbarForTarget

## Declaration

```csharp
public static void EditorToolbarForTarget(Object target);
```

## Declaration

```csharp
public static void EditorToolbarForTarget(GUIContent content,
Object target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target object. |
| content | An optional prefix label. |

### Description

Makes a toolbar populated with the collection of editor tools that match the EditorToolAttribute of the target object.
