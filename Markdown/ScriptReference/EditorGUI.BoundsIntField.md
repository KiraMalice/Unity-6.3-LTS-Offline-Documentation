---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.BoundsIntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.BoundsIntField.html"
source_sha256: d3cdb962128804c59a0d2503b6f222020e99de371c9ac25753bc38fb0c416671
---

# [EditorGUI](EditorGUI.md).BoundsIntField

## Declaration

```csharp
public static BoundsInt BoundsIntField(Rect position,
BoundsInt value);
```

## Declaration

```csharp
public static BoundsInt BoundsIntField(Rect position,
string label,
BoundsInt value);
```

## Declaration

```csharp
public static BoundsInt BoundsIntField(Rect position,
GUIContent label,
BoundsInt value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Optional label to display above the field. |
| value | The value to edit. |

### Returns

**BoundsInt**
The value entered by the user.

### Description

Makes Position and Size field for entering a [BoundsInt](BoundsInt.md).

See also [Extending the editor](../Manual/ExtendingTheEditor.md).
