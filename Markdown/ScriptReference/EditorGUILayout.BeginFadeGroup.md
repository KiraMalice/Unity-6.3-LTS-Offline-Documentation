---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.BeginFadeGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.BeginFadeGroup.html"
source_sha256: 260d19db398ea22119745326bc16c1ffad57ae0a05bd9088c52a417a00469c4f
---

# [EditorGUILayout](EditorGUILayout.md).BeginFadeGroup

## Declaration

```csharp
public static bool BeginFadeGroup(float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | A value between 0 and 1, 0 being hidden, and 1 being fully visible. |

### Returns

**bool**
If the group is visible or not.

### Description

Begins a group that can be be hidden/shown and the transition will be animated.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutBeginFadeGroup.gif)
  
*Fade Group*

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AnimatedValues;

public class MyWindow : EditorWindow
{
    AnimBool m_ShowExtraFields;
    string m_String;
    Color m_Color = Color.white;
    int m_Number = 0;

    [MenuItem("Window/My Window")]
    static void Init()
    {
        MyWindow window = (MyWindow)EditorWindow.GetWindow(typeof(MyWindow));
    }

    void OnEnable()
    {
        m_ShowExtraFields = new AnimBool(true);
        m_ShowExtraFields.valueChanged.AddListener(Repaint);
    }

    void OnGUI()
    {
        m_ShowExtraFields.target = EditorGUILayout.ToggleLeft("Show extra fields", m_ShowExtraFields.target);

        //Extra block that can be toggled on and off.
        if (EditorGUILayout.BeginFadeGroup(m_ShowExtraFields.faded))
        {
            EditorGUI.indentLevel++;
            EditorGUILayout.PrefixLabel("Color");
            m_Color = EditorGUILayout.ColorField(m_Color);
            EditorGUILayout.PrefixLabel("Text");
            m_String = EditorGUILayout.TextField(m_String);
            EditorGUILayout.PrefixLabel("Number");
            m_Number = EditorGUILayout.IntSlider(m_Number, 0, 10);
            EditorGUI.indentLevel--;
        }

        EditorGUILayout.EndFadeGroup();
    }
}
```
