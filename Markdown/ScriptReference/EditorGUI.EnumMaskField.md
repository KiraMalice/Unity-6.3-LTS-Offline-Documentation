---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.EnumMaskField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.EnumMaskField.html"
source_sha256: e520c8c1714195af200686f60cc76ab347cf892bb3b7d3fabe8253635b892039
---

**Method group is Obsolete**

# [EditorGUI](EditorGUI.md).EnumMaskField

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskField(Rect position,
Enum enumValue);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskField(Rect position,
string label,
Enum enumValue);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskField(Rect position,
GUIContent label,
Enum enumValue);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskField(Rect position,
Enum enumValue,
GUIStyle style);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskField(Rect position,
string label,
Enum enumValue,
GUIStyle style);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskField(Rect position,
GUIContent label,
Enum enumValue,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for this control. |
| label | Caption/label for the control. |
| enumValue | Enum to use for the flags. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**Enum**
A selection BitMask where each bit represents an Enum value index. (Note this returned value is not itself an Enum).

### Description

This method is obsolete. Use [EditorGUI.EnumFlagsField](EditorGUI.EnumFlagsField.md) instead.  
  
Makes a field for enum based masks.

![](../../StaticFiles/ScriptRefImages/MaskField.png)
  
*Simple window that shows the enum mask field.*
