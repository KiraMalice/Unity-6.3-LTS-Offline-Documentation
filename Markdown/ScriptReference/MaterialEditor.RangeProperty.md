---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.RangeProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.RangeProperty.html"
source_sha256: cbe21c3e520d936cf154bb733e01381e2d9769e37be3f927b1229193c102b0c6
---

# [MaterialEditor](MaterialEditor.md).RangeProperty

## Declaration

```csharp
public float RangeProperty(MaterialProperty prop,
string label);
```

## Declaration

```csharp
public float RangeProperty(Rect position,
MaterialProperty prop,
string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label for the property. |
| prop | The property to edit. |
| position | Position and size of the range slider control. |

### Description

Draw a range slider for a range shader property.

To create a custom material editor, first you need to create the custom editor class and save it in the Assets/Editor folder, then reference the class name in your shader. For example:

```csharp
 CustomEditor "MaterialRangePropertyExample"
```

Here is an example showing a Range slider, affecting the shader's Glossiness property:

```csharp
using UnityEngine;
using UnityEditor;

public class MaterialRangePropertyExample : MaterialEditor
{
    public override void OnInspectorGUI( )
    {
        serializedObject.Update( );
        SerializedProperty matShader = serializedObject.FindProperty( "m_Shader" );

        if( !isVisible )
            return;

        Material mat = target as Material;
        MaterialProperty Glossiness = GetMaterialProperty( new Object[] { mat }, "_Glossiness" );

        if( Glossiness == null )
            return;

        EditorGUI.BeginChangeCheck( );

        RangeProperty( Glossiness, "Glossiness" );

        if( EditorGUI.EndChangeCheck( ) )
            PropertiesChanged( );
    }
}
```

Here is a similar example, using the Rect parameter to position and size the slider control within the custom material editor pane:

```csharp
using UnityEngine;
using UnityEditor;

public class MaterialRangePropertyWithRectExample : MaterialEditor
{
    public override void OnInspectorGUI( )
    {
        serializedObject.Update( );
        SerializedProperty matShader = serializedObject.FindProperty( "m_Shader" );

        if( !isVisible )
            return;

        Material mat = target as Material;
        MaterialProperty Glossiness = GetMaterialProperty( new Object[] { mat }, "_Glossiness" );

        if( Glossiness == null )
            return;

        EditorGUI.BeginChangeCheck( );

        RangeProperty( new Rect( 20, 60, 300, 20 ), Glossiness, "Glossiness" );

        if( EditorGUI.EndChangeCheck( ) )
            PropertiesChanged( );
    }
}
```

This is what the example editor pane looks like:  
  
![](../../StaticFiles/ScriptRefImages/MaterialEditorRangeProperty.png)  
*Example material editor in Inspector.*
