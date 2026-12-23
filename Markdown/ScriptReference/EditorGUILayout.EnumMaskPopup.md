---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.EnumMaskPopup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.EnumMaskPopup.html"
source_sha256: 691ce87fd767383ec3412f4eb0a82e4af97dc103e1ed61be53c531a5b415e966
---

**Method group is Obsolete**

# [EditorGUILayout](EditorGUILayout.md).EnumMaskPopup

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(string label,
Enum selected,
params GUILayoutOption[] options);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(string label,
Enum selected,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(GUIContent label,
Enum selected,
params GUILayoutOption[] options);
```

## Declaration

```csharp
Obsolete 


public static Enum EnumMaskPopup(GUIContent label,
Enum selected,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| selected | The enum options the field shows. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | Optional layout options. |

### Returns

**Enum**
The enum options that has been selected by the user.

### Description

This method is obsolete. Use [EditorGUILayout.EnumFlagsField](EditorGUILayout.EnumFlagsField.md) instead.  
  
Make an enum popup selection field for a bitmask.

Takes an enum with the [Flags](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.Flags.md) attribute as input parameter and returns the enum values selected by the user.  
  
Additional resources:[EditorGUI.EnumPopup](EditorGUI.EnumPopup.md).
