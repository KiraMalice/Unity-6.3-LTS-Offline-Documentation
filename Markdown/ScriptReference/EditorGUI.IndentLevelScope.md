---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.IndentLevelScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.IndentLevelScope.html"
source_sha256: 459a82fbd0916eb5178e76c17ad1e9585ed10715c757e23ab1a1feb29485843f
---

# IndentLevelScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Scope for managing the indent level of the field labels.

See [EditorGUI.indentLevel](EditorGUI-indentLevel.md).

```csharp
using UnityEditor;
using UnityEngine;

class EditorGUIIndent : EditorWindow
{
    [MenuItem("Examples/Indent usage")]
    static void Init()
    {
        var window = GetWindow<EditorGUIIndent>();
        window.position = new Rect(0, 0, 100, 100);
        window.Show();
    }

    void OnGUI()
    {
        var obj = Selection.activeTransform;
        EditorGUILayout.LabelField("Name:", obj ? obj.name : "Select an Object");
        if (obj)
        {
            // Indent block
            using (new EditorGUI.IndentLevelScope())
            {
                EditorGUILayout.LabelField("Position:", obj.position.ToString());
                EditorGUILayout.LabelField("Rotation:", obj.rotation.eulerAngles.ToString());
                // Indent inner block even more
                using (new EditorGUI.IndentLevelScope())
                {
                    EditorGUILayout.LabelField("X:", obj.rotation.x.ToString());
                    EditorGUILayout.LabelField("Y:", obj.rotation.y.ToString());
                    EditorGUILayout.LabelField("Z:", obj.rotation.z.ToString());
                    EditorGUILayout.LabelField("W:", obj.rotation.w.ToString());
                }
                EditorGUILayout.LabelField("Scale:", obj.localScale.ToString());
            }
        }
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUI.IndentLevelScope](EditorGUI.IndentLevelScope-ctor.md) | Creates an IndentLevelScope and increases the EditorGUI indent level. |
