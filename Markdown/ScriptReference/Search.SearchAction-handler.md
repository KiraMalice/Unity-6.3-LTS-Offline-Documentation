---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchAction-handler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchAction-handler.html"
source_sha256: 6f5cc990d1caf60504762dc4542f0a428218fbad5e81fcf3006718ef574a26ed
---

# [SearchAction](Search.SearchAction.md).handler

## Declaration

```csharp
public Action<SearchItem> handler;
```

### Description

This handler is used for actions that do not support multi-selection.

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
