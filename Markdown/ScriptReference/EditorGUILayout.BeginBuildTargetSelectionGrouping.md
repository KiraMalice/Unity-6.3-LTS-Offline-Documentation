---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.BeginBuildTargetSelectionGrouping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.BeginBuildTargetSelectionGrouping.html"
source_sha256: 11523045f21a1e89232a07c907fa3ab3fb4b219c0c17789958ab63296532f781
---

# [EditorGUILayout](EditorGUILayout.md).BeginBuildTargetSelectionGrouping

## Declaration

```csharp
public static BuildTargetGroup BeginBuildTargetSelectionGrouping();
```

### Description

Begin a build target grouping and get the selected BuildTargetGroup back.

![](../../StaticFiles/ScriptRefImages/BuildTargetGroupExampleExtended.png)
  
*Build Target Selection Group*

```csharp
using UnityEditor;

public class BuildTargetGroupExample : EditorWindow
{
    [MenuItem("Examples/Begin-End BuildTarget Grouping")]
    static void Init()
    {
        BuildTargetGroupExample window =
            (BuildTargetGroupExample)EditorWindow.GetWindow(typeof(BuildTargetGroupExample), true,
                "My Custom Editor Window");
        window.Show();
    }

    void OnGUI()
    {
        BuildTargetGroup selectedBuildTargetGroup = EditorGUILayout.BeginBuildTargetSelectionGrouping();
        if (selectedBuildTargetGroup == BuildTargetGroup.Android)
        {
            EditorGUILayout.LabelField("Android specific things");
        }

        if (selectedBuildTargetGroup == BuildTargetGroup.Standalone)
        {
            EditorGUILayout.LabelField("Standalone specific things");
        }

        EditorGUILayout.EndBuildTargetSelectionGrouping();
    }
}
```
