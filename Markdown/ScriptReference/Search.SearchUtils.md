---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.html"
source_sha256: 9a58da875d782b4959206e22013af5cb7d221f22c6360dcc13adaf69287d7245
---

# SearchUtils

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Provides various utility functions that are used by [SearchProvider](Search.SearchProvider.md).

```csharp
using System;
using System.Collections;
using System.Globalization;
using System.Linq;
using UnityEditor.Search;
using UnityEditor;
using UnityEngine;

/// <summary>
/// Custom provider showing how to implement a custom Query Engine supporting a Spatial search filter.
/// </summary>
public static class SpatialProvider
{
    internal static string type = "spl";
    internal static string displayName = "Spatial";

    static GameObject[] s_GameObjects;
    static QueryEngine<GameObject> s_QueryEngine;

    [SearchItemProvider]
    internal static SearchProvider CreateProvider()
    {
        return new SearchProvider(type, displayName)
        {
            active = false,
            filterId = "spl:",
            onEnable = OnEnable,
            fetchItems = (context, items, provider) => SearchItems(context, provider),
            fetchLabel = FetchLabel,
            fetchDescription = FetchDescription,
            fetchThumbnail = FetchThumbnail,
            fetchPreview = FetchPreview,
            trackSelection = TrackSelection,
            isExplicitProvider = false,
        };
    }

    static void OnEnable()
    {
        s_GameObjects = SearchUtils.FetchGameObjects().ToArray();
        s_QueryEngine = new QueryEngine<GameObject>();

        // Id supports all operators
        s_QueryEngine.AddFilter("id", go => go.GetInstanceID());
        // Name supports only :, = and !=
        s_QueryEngine.AddFilter("n", go => go.name, new[] {":", "=", "!="});

        // Add distance filtering. Does not support :.
        s_QueryEngine.AddFilter("dist", DistanceHandler, DistanceParamHandler, new[] {"=", "!=", "<", ">", "<=", ">="});
    }


    static IEnumerator SearchItems(SearchContext context, SearchProvider provider)
    {
        var query = s_QueryEngine.ParseQuery(context.searchQuery);
        if (!query.valid)
            yield break;

        var filteredObjects = query.Apply(s_GameObjects);
        foreach (var filteredObject in filteredObjects)
        {
            yield return provider.CreateItem(filteredObject.GetInstanceID().ToString(), null, null, null, filteredObject.GetInstanceID());
        }
    }


    static string FetchLabel(SearchItem item, SearchContext context)
    {
        if (item.label != null)
            return item.label;

        var go = ObjectFromItem(item);
        if (!go)
            return item.id;

        var transformPath = SearchUtils.GetTransformPath(go.transform);
        var components = go.GetComponents<Component>();
        if (components.Length > 2 && components[1] && components[components.Length - 1])
            item.label = $"{transformPath} ({components[1].GetType().Name}..{components[components.Length - 1].GetType().Name})";
        else if (components.Length > 1 && components[1])
            item.label = $"{transformPath} ({components[1].GetType().Name})";
        else
            item.label = $"{transformPath} ({item.id})";

        return item.label;
    }


    static string FetchDescription(SearchItem item, SearchContext context)
    {
        var go = ObjectFromItem(item);
        return (item.description = SearchUtils.GetHierarchyPath(go));
    }


    static Texture2D FetchThumbnail(SearchItem item, SearchContext context)
    {
        var obj = ObjectFromItem(item);
        if (obj == null)
            return null;

        return item.thumbnail = GetThumbnailForGameObject(obj);
    }

    static Texture2D FetchPreview(SearchItem item, SearchContext context, Vector2 size, FetchPreviewOptions options)
    {
        var obj = ObjectFromItem(item);
        if (obj == null)
            return item.thumbnail;

        var assetPath = SearchUtils.GetHierarchyAssetPath(obj, true);
        if (string.IsNullOrEmpty(assetPath))
            return item.thumbnail;

        if (options.HasFlag(FetchPreviewOptions.Large))
        {
            if (AssetPreview.GetAssetPreview(obj) is Texture2D tex)
                return tex;
        }
        return GetAssetPreviewFromPath(assetPath, size, options);
    }


    static void TrackSelection(SearchItem item, SearchContext context)
    {
        var obj = ObjectFromItem(item);
        if (obj)
            Selection.activeGameObject = obj;
        if (SceneView.lastActiveSceneView != null)
            SceneView.lastActiveSceneView.FrameSelected();
    }

    static float DistanceHandler(GameObject go, Vector3 p)
    {
        return (go.transform.position - p).magnitude;
    }

    static Vector3 DistanceParamHandler(string param)
    {
        if (param == "selection")
        {
            var centerPoint = Selection.gameObjects.Select(go => go.transform.position).Aggregate((v1, v2) => v1 + v2);
            centerPoint /= Selection.gameObjects.Length;
            return centerPoint;
        }

        if (param.StartsWith("[") && param.EndsWith("]"))
        {
            param = param.Trim('[', ']');
            var vectorTokens = param.Split(',');
            var vectorValues = vectorTokens.Select(token => float.Parse(token, CultureInfo.InvariantCulture.NumberFormat)).ToList();
            while (vectorValues.Count < 3)
                vectorValues.Add(0f);
            return new Vector3(vectorValues[0], vectorValues[1], vectorValues[2]);
        }

        var obj = s_GameObjects.FirstOrDefault(go => go.name == param);
        if (!obj)
            return Vector3.zero;
        return obj.transform.position;
    }

    static GameObject ObjectFromItem(SearchItem item)
    {
        var instanceID = Convert.ToInt32(item.id);
        var obj = EditorUtility.InstanceIDToObject(instanceID) as GameObject;
        return obj;
    }

    static Texture2D GetThumbnailForGameObject(GameObject go)
    {
        var thumbnail = PrefabUtility.GetIconForGameObject(go);
        if (thumbnail)
            return thumbnail;
        return EditorGUIUtility.ObjectContent(go, go.GetType()).image as Texture2D;
    }

    static Texture2D GetAssetPreviewFromPath(string path, Vector2 previewSize, FetchPreviewOptions previewOptions)
    {
        var obj = AssetDatabase.LoadAssetAtPath<UnityEngine.Object>(path);
        if (obj == null)
            return null;
        var preview = AssetPreview.GetAssetPreview(obj);
        if (preview == null || previewOptions.HasFlag(FetchPreviewOptions.Large))
        {
            var largePreview = AssetPreview.GetMiniThumbnail(obj);
            if (preview == null || (largePreview != null && largePreview.width > preview.width))
                preview = largePreview;
        }
        return preview;
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [entrySeparators](Search.SearchUtils-entrySeparators.md) | Separators used to split an entry into indexable tokens. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateGroupProvider](Search.SearchUtils.CreateGroupProvider.md) | Copy of a search provider to create a new group copy. |
| [CreateQuery](Search.SearchUtils.CreateQuery.md) | Creates a new search query. |
| [CreateSceneResult](Search.SearchUtils.CreateSceneResult.md) | Creates a search item compatible with the scene provider. |
| [EnumerateAllQueries](Search.SearchUtils.EnumerateAllQueries.md) | Enumerate all user and project search queries. |
| [FetchGameObjects](Search.SearchUtils.FetchGameObjects.md) | Utility function to fetch all the game objects in a particular scene. |
| [FindQuery](Search.SearchUtils.FindQuery.md) | Find a given search query given its GUID. |
| [FindShiftLeftVariations](Search.SearchUtils.FindShiftLeftVariations.md) | Extract all variations on a word. As an example: the word hello would have the following variations: h, he, hel, hell, hello. |
| [FormatBytes](Search.SearchUtils.FormatBytes.md) | Formats a number into a file size in bytes string. |
| [FormatCount](Search.SearchUtils.FormatCount.md) | Formats a number into a shorten number string. |
| [FrameAssetFromPath](Search.SearchUtils.FrameAssetFromPath.md) | Ping an asset in the project browser. |
| [GetAssetPath](Search.SearchUtils.GetAssetPath.md) | Returns the asset path of a search item if any. |
| [GetAssetPreviewFromPath](Search.SearchUtils.GetAssetPreviewFromPath.md) | Returns a preview texture to be used in the search view. |
| [GetAssetThumbnailFromPath](Search.SearchUtils.GetAssetThumbnailFromPath.md) | Returns a thumbnail texture to be used in the search view. |
| [GetHierarchyAssetPath](Search.SearchUtils.GetHierarchyAssetPath.md) | Get the path of the scene (or prefab) containing a GameObject. |
| [GetHierarchyPath](Search.SearchUtils.GetHierarchyPath.md) | Get the hierarchy path of a GameObject including the scene name if includeScene is set to true. |
| [GetMainAssetInstanceID](Search.SearchUtils.GetMainAssetInstanceID.md) | Returns an asset instance ID. |
| [GetMainWindowCenteredPosition](Search.SearchUtils.GetMainWindowCenteredPosition.md) | Returns a UnityEngine.Rect to center a window on the main Unity Editor window. |
| [GetObjectPath](Search.SearchUtils.GetObjectPath.md) | Get the path of a Unity Object. If it is a GameObject or a Component it is the . Else it is the asset name. |
| [GetSceneObjectPreview](Search.SearchUtils.GetSceneObjectPreview.md) | Returns a scene object preview to be used in the search view. |
| [GetTransformPath](Search.SearchUtils.GetTransformPath.md) | Format the pretty name of a Transform component by appending all the parent hierarchy names. |
| [GetTypeIcon](Search.SearchUtils.GetTypeIcon.md) | Returns a thumbnail for a given type that can be displayed in a search view. See SearchProvider.fetchThumbnail. |
| [MatchSearchGroups](Search.SearchUtils.MatchSearchGroups.md) | Helper function to match a string against the SearchContext. This will try to match the search query against each token of content (similar to the AddComponent menu workflow). |
| [OpenQuery](Search.SearchUtils.OpenQuery.md) | Open a search view for a given query. |
| [PingAsset](Search.SearchUtils.PingAsset.md) | Ping an object. |
| [SelectMultipleItems](Search.SearchUtils.SelectMultipleItems.md) | Select and ping multiple objects in the Project Browser. |
| [ShowColumnSelector](Search.SearchUtils.ShowColumnSelector.md) | Opens an auxiliary column selector window to allow the user to search for a column to be added. |
| [ShowIconPicker](Search.SearchUtils.ShowIconPicker.md) | Opens a search picker to select an icon. |
| [SplitCamelCase](Search.SearchUtils.SplitCamelCase.md) | Tokenize a string each capital letter. |
| [SplitEntryComponents](Search.SearchUtils.SplitEntryComponents.md) | Split an entry according to a specified list of separators. |
| [SplitFileEntryComponents](Search.SearchUtils.SplitFileEntryComponents.md) | Split a file entry according to a list of separators and find all the variations on the entry name. |
| [StartDrag](Search.SearchUtils.StartDrag.md) | Utility function used to initiate a drag operation from a search view. |
| [TryParse](Search.SearchUtils.TryParse.md) | Try to parse an expression into a number. |
