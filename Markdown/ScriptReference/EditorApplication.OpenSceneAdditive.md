---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.OpenSceneAdditive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.OpenSceneAdditive.html"
source_sha256: 37d7de1be4d3f4daf92c5acf0d86e54e9404227ddf4601e03e6b96ad1eb1cb7c
---

**Method group is Obsolete**

# [EditorApplication](EditorApplication.md).OpenSceneAdditive

## Declaration

```csharp
Obsolete 


public static void OpenSceneAdditive(string path);
```

### Description

Opens the Scene at `path` additively.

All paths are relative to the project folder. Like: "Assets/MyScenes/MyScene.unity".

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    [MenuItem("Example/Load Scene Additive")]
    static void Apply()
    {
        string strScenePath = AssetDatabase.GetAssetPath(Selection.activeObject);
        if (strScenePath == null || !strScenePath.Contains(".unity"))
        {
            EditorUtility.DisplayDialog("Select Scene", "You Must Select a Scene!", "OK");
            EditorApplication.Beep();
            return;
        }
        Debug.Log("Opening " + strScenePath + " additively");
        EditorApplication.OpenSceneAdditive(strScenePath);
    }
}
```
