---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchAction-closeWindowAfterExecution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchAction-closeWindowAfterExecution.html"
source_sha256: 852d613bca00fb660607ae0f014359e7d861130cd4ac760a680527a80c1aae78
---

# [SearchAction](Search.SearchAction.md).closeWindowAfterExecution

## Declaration

```csharp
public bool closeWindowAfterExecution;
```

### Description

Indicates if the search view should be closed after the action execution.

```csharp
new SearchAction("asset", "print_dependencies", new GUIContent("Print Dependencies", null, "Print all dependencies of an asset."))
{
    // If this action is the default, double-clicking on an item to execute this action will not close the Search window.
    closeWindowAfterExecution = false,

    // Handler for a single item.
    handler = (item) =>
    {
        var asset = item.ToObject();
        if (!asset)
            return;
        var path = AssetDatabase.GetAssetPath(asset);
        if (string.IsNullOrEmpty(path))
            return;

        var dependencyPaths = AssetDatabase.GetDependencies(path);
        foreach (var dependencyPath in dependencyPaths)
        {
            var o = AssetDatabase.LoadAssetAtPath<UnityEngine.Object>(dependencyPath);
            if (o != null)
                Debug.Log(dependencyPath, o);
        }
    }
},
```
