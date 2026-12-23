---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.RectIntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.RectIntField.html"
source_sha256: dc3aae4c12aa974cccbc4a84809426ce0576dd0cbfbb256afdc380cca7cb07aa
---

# [EditorGUI](EditorGUI.md).RectIntField

## Declaration

```csharp
public static RectInt RectIntField(Rect position,
RectInt value);
```

## Declaration

```csharp
public static RectInt RectIntField(Rect position,
string label,
RectInt value);
```

## Declaration

```csharp
public static RectInt RectIntField(Rect position,
GUIContent label,
RectInt value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Optional label to display above the field. |
| value | The value to edit. |

### Returns

**RectInt**
The value entered by the user.

### Description

Makes an X, Y, W, and H field for entering a [RectInt](RectInt.md).
