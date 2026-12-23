---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.BeginProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.BeginProperty.html"
source_sha256: 7634bdf5f25d5f49adb5e7d1be0fe7e9e5c16f02a21cc5acbecb9462e875db16
---

# [MaterialEditor](MaterialEditor.md).BeginProperty

## Declaration

```csharp
public static void BeginProperty(MaterialProperty property);
```

## Declaration

```csharp
public static void BeginProperty(Rect rect,
MaterialProperty property);
```

## Declaration

```csharp
public static void BeginProperty(SerializedProperty property);
```

## Declaration

```csharp
public static void BeginProperty(Rect rect,
SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The box which encloses the GUI control. May include a label. |
| property | The property this GUI control modifies. |

### Description

Creates a wrapper enabling the Unity Editor to display GUI controls for the property.

The [MaterialEditor](MaterialEditor.md) has methods that display specific Material Properties such as [MaterialEditor.ShaderProperty](MaterialEditor.ShaderProperty.md), or [MaterialEditor.TextureProperty](MaterialEditor.TextureProperty.md).  
  
However, if you display a Property with a GUI control (such as [EditorGUI.Toggle](EditorGUI.Toggle.md)) instead of one of these methods, you can use a property wrapper to configure the visual presentation of this Property. Using a property wrapper enables you to display MaterialVariant overrides in a bold font, provide access to the Apply/Revert options via a right-click menu, disable the GUI for locked Properties, and set the appearance when editing multiple different values.  
  
Property wrappers begin with BeginProperty and end with [MaterialEditor.EndProperty](MaterialEditor.EndProperty.md).
If you do not provide a rect parameter, the Editor tries to determine one by calling [GUILayoutUtility.GetLastRect](GUILayoutUtility.GetLastRect.md) at the end of the scope.  
  
If you use a custom method to display [Material.renderQueue](Material-renderQueue.md), [Material.doubleSidedGI](Material-doubleSidedGI.md), [Material.enableInstancing](Material-enableInstancing.md) or [Material.globalIlluminationFlags](Material-globalIlluminationFlags.md), you can create a property wrapper around the field by using the corresponding [SerializedProperty](SerializedProperty.md).  
  
Additional resources: [MaterialEditor.ShaderProperty](MaterialEditor.ShaderProperty.md), [SerializedProperty](SerializedProperty.md), [MaterialEditor.EndProperty](MaterialEditor.EndProperty.md).
