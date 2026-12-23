---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.GetPropertyHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.GetPropertyHeight.html"
source_sha256: b2189d7269f3f035f9dcdf51d0073db6764dc5f260e9d1a21ed1d66fdb060ff7
---

# [EditorGUI](EditorGUI.md).GetPropertyHeight

## Declaration

```csharp
public static float GetPropertyHeight(SerializedProperty property,
bool includeChildren);
```

## Declaration

```csharp
public static float GetPropertyHeight(SerializedPropertyType type,
GUIContent label);
```

## Declaration

```csharp
public static float GetPropertyHeight(SerializedProperty property,
GUIContent label = null,
bool includeChildren = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | Height of the property area. |
| label | Descriptive text or image. |
| includeChildren | Should the returned height include the height of child properties? |

### Description

Get the height needed for a [PropertyField](EditorGUI.PropertyField.md) control.

The height is based on the type of the SerializedProperty, and inclues the height of all expanded children
if the includeChildren parameter is set to true, which is the default.
If the property has a custom PropertyDrawer, the function will return the height returned by that drawer.
The includeChildren parameter is ignored in that case, as PropertyDrawers always include children.
