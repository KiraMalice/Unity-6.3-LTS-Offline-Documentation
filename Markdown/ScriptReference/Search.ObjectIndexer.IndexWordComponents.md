---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ObjectIndexer.IndexWordComponents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ObjectIndexer.IndexWordComponents.html"
source_sha256: 41326e14a53acc498ac477a710388e18bb7d08284289cc863cf85e5f40bfbf66
---

# [ObjectIndexer](Search.ObjectIndexer.md).IndexWordComponents

## Declaration

```csharp
public void IndexWordComponents(int documentIndex,
ref string word);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentIndex | Document where the indexed word was found. |
| word | Word to add to the index. |

### Description

Splits a word into multiple variations.

See [IndexPropertyComponents](Search.ObjectIndexer.IndexPropertyComponents.md) for some examples on how a value can be split into multiple variations. [IndexWordComponents](Search.ObjectIndexer.IndexWordComponents.md) performs the same task for words.

```csharp
using UnityEditor;
using UnityEditor.Search;

static class Example_ObjectIndexer_IndexWordComponents
{
    [CustomObjectIndexer(typeof(SceneAsset), version = 2 /* update me when the code below changes */)]
    internal static void IndexSceneName(CustomObjectIndexerTarget context, ObjectIndexer indexer)
    {
        if (!(context.target is SceneAsset sceneAsset))
            return;

        indexer.IndexWordComponents(context.documentIndex, sceneAsset.name);
    }

}
```
