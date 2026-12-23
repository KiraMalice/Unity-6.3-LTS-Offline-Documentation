---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchAction-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchAction-enabled.html"
source_sha256: 8e3fc42926335914187c8c115a4c4cff09f281e8edbee1fafde16ab40a3d9ded
---

# [SearchAction](Search.SearchAction.md).enabled

## Declaration

```csharp
public Func<IReadOnlyCollection<SearchItem>,bool> enabled;
```

### Description

Callback used to check if the action is enabled based on the current context.

```csharp
new SearchAction("scene", "toggle_cast_shadows", new GUIContent("Toggle Cast Shadows", null, "Toggle Cast Shadows on a Mesh"))
{
    // Only enable this action if any of the selected items are actually a GameObject with a MeshRenderer.
    enabled = items =>
    {
        foreach (var searchItem in items)
        {
            var go = searchItem.ToObject<GameObject>();
            if (!go)
                continue;
            var mesh = go.GetComponent<MeshRenderer>();
            if (mesh)
                return true;
        }
        return false;
    },
    // Handler for multiple items: (used when multi selection is used in the Search Window).
    execute = (items) =>
    {
        foreach (var searchItem in items)
        {
            var go = searchItem.ToObject<GameObject>();
            if (!go)
                continue;
            var mesh = go.GetComponent<MeshRenderer>();
            if (!mesh)
                continue;
            mesh.shadowCastingMode = mesh.shadowCastingMode == ShadowCastingMode.Off ? ShadowCastingMode.On : ShadowCastingMode.Off;
        }
    }
},
```
