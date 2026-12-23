---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.EndBuildTargetSelectionGrouping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.EndBuildTargetSelectionGrouping.html"
source_sha256: 3f26068d0c6c63e3337c34e59f75f0b688dbadac155596303a2a563122ada894
---

# [EditorGUILayout](EditorGUILayout.md).EndBuildTargetSelectionGrouping

## Declaration

```csharp
public static void EndBuildTargetSelectionGrouping();
```

### Description

Close a group started with BeginBuildTargetSelectionGrouping.

See Also: [EditorGUILayout.BeginBuildTargetSelectionGrouping](EditorGUILayout.BeginBuildTargetSelectionGrouping.md).  
  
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
