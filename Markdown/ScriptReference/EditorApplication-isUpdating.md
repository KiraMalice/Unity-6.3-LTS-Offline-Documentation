---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-isUpdating.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-isUpdating.html"
source_sha256: 49c61d44e5fbeb567e4438c2276675fdfcc9e57410c2356dd65cc110c54163e9
---

# [EditorApplication](EditorApplication.md).isUpdating

## Declaration

```csharp
public static bool isUpdating;
```

### Description

True if the Editor is currently refreshing the AssetDatabase.

During AssetDatabase refreshing time, the editor checks to see if any files have changed,
whether they need to be reimported, and reimports them. The isUpdating property will return
true or false depending on whether the AssetDatabase is being loaded or not. (Read Only)

```csharp
using UnityEditor;

public class NewSceneWhileNotUpdating
{
    // Simple editor Script that lets you create a new
    // Scene if editor is not updating.

    [MenuItem("Example/New Scene while not updating")]
    static void EditorPlaying()
    {
        if (!EditorApplication.isUpdating)
        {
            EditorApplication.NewScene();
        }
    }
}
```
