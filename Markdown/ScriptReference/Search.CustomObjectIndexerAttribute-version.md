---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.CustomObjectIndexerAttribute-version.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.CustomObjectIndexerAttribute-version.html"
source_sha256: 31d6fbb462a6835adb6b2ebbf1aae30bb960cf2a4d2977c2f0447dd636cfa0a1
---

# [CustomObjectIndexerAttribute](Search.CustomObjectIndexerAttribute.md).version

## Declaration

```csharp
public int version;
```

### Description

Version of the custom indexer. Increment this number to have the indexer re-index the indexes.

Each time you modify the code of a custom indexer, increment its `version` number in order to update the search indexes.

```csharp
[CustomObjectIndexer(typeof(SceneAsset), version = 2 /* update me when the code below changes */)]
internal static void IndexSceneName(CustomObjectIndexerTarget context, ObjectIndexer indexer)
{
    if (!(context.target is SceneAsset sceneAsset))
        return;

    indexer.IndexWordComponents(context.documentIndex, sceneAsset.name);
}
```
