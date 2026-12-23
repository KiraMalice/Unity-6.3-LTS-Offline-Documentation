---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.EnumMaskPopup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.EnumMaskPopup.html"
source_sha256: 0829fadb66ff699cdbea2f55761dd288f7ab6e027b2ea816d8e26e00f45658f3
---

**Method group is Obsolete**

# [EditorGUI](EditorGUI.md).EnumMaskPopup

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(Rect position,
string label,
Enum selected);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(Rect position,
string label,
Enum selected,
GUIStyle style);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(Rect position,
GUIContent label,
Enum selected);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(Rect position,
GUIContent label,
Enum selected,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Optional label in front of the field. |
| selected | The enum options the field shows. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**Enum**
The enum options that has been selected by the user.

### Description

This method is obsolete. Use [EditorGUI.EnumFlagsField](EditorGUI.EnumFlagsField.md) instead.  
  
Makes an enum popup selection field for a bitmask.

Takes an enum with the [Flags](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.Flags.md) attribute as input parameter and returns the enum values selected by the user.  
  
Additional resources:[EditorGUI.EnumPopup](EditorGUI.EnumPopup.md).
