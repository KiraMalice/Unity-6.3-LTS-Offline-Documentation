---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ObjectField.DoObjectField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ObjectField.DoObjectField.html"
source_sha256: 85aa6de281a3cae707f60935876020a7a92cc4539657f513a9aa0ac6fc122699
---

# [ObjectField](Search.ObjectField.md).DoObjectField

## Declaration

```csharp
public static Object DoObjectField(Rect position,
Object obj,
Type objType,
GUIContent label,
Search.SearchContext context,
Search.SearchViewFlags searchViewFlags);
```

## Declaration

```csharp
public static void DoObjectField(Rect position,
SerializedProperty property,
Type objType,
GUIContent label,
Search.SearchContext context,
Search.SearchViewFlags searchViewFlags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position to draw the control in the current view. |
| obj | Currently selected object. |
| objType | Type of the object to be picked. |
| label | Label displayed left of the control. |
| context | Search context used to open the advanced search picker. |
| searchViewFlags | Search view flags used to open the advanced search picker. |
| property | Serialized property holding the selected object. |

### Returns

**Object**
Returns the selected object.

### Description

Draw an IMGUI advanced object field.
