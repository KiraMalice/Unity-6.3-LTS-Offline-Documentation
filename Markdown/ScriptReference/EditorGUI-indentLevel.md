---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI-indentLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI-indentLevel.html"
source_sha256: 88698624295b6004776e8546445da609ea1c5b5c1f596144880a30abccd704dc
---

# [EditorGUI](EditorGUI.md).indentLevel

## Declaration

```csharp
public static int indentLevel;
```

### Description

The indent level of the field labels.

[EditorGUILayout.LabelField](EditorGUILayout.LabelField.md) will display the string given as an argument. This string can be displayed at a horizontal position, and the position changed by [indentLevel](EditorGUI-indentLevel.md). As [indentLevel](EditorGUI-indentLevel.md) increases the labels will move right. Decreasing [indentLevel](EditorGUI-indentLevel.md) will move labels to the left.  
![](../../StaticFiles/ScriptRefImages/EditorGUIIndent.png)  
*Shows info of the selected object.*

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class EditorGUIIndent : EditorWindow
{
    [MenuItem("Examples/indentLevel demo")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUIIndent));
        window.position = new Rect(100, 100, 300, 150);
        window.Show();
    }

    void OnGUI()
    {
        Transform obj = Selection.activeTransform;
        EditorGUILayout.LabelField("Name:", obj ? obj.name : "Select an Object");

        if (obj)
        {
            // Indent further the area of position and rotation
            EditorGUI.indentLevel++;
            EditorGUILayout.LabelField("Position:", obj.position.ToString());
            EditorGUILayout.LabelField("Rotation:", obj.rotation.eulerAngles.ToString());

            // Indent further again the area of rotation values
            EditorGUI.indentLevel++;
            EditorGUILayout.LabelField("X:", obj.rotation.x.ToString());
            EditorGUILayout.LabelField("Y:", obj.rotation.y.ToString());
            EditorGUILayout.LabelField("Z:", obj.rotation.z.ToString());
            EditorGUILayout.LabelField("W:", obj.rotation.w.ToString());

            // End of inner area
            EditorGUI.indentLevel--;
            EditorGUILayout.LabelField("Scale:", obj.localScale.ToString());

            // End of area
            EditorGUI.indentLevel--;
        }
    }
}
```

To maximize future compatibility, do not make assumptions about what a specific indent level means,
but instead just increase or decrease by one around blocks of controls that need to be more indented, as in the example above.
