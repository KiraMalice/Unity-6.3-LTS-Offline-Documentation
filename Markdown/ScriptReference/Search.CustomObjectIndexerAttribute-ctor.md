---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.CustomObjectIndexerAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.CustomObjectIndexerAttribute-ctor.html"
source_sha256: fd41cde6efed55364a3a3c60809b4e114447fc9c1909f00ab14bea703df862ea
---

# CustomObjectIndexerAttribute Constructor

## Declaration

```csharp
public CustomObjectIndexerAttribute(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Type of object to be indexed. |

### Description

Register a new Indexing function bound to the specific type.

```csharp
[CustomObjectIndexer(typeof(SceneAsset), version = 2 /* update me when the code below changes */)]
internal static void IndexSceneName(CustomObjectIndexerTarget context, ObjectIndexer indexer)
{
    if (!(context.target is SceneAsset sceneAsset))
        return;

    indexer.IndexWordComponents(context.documentIndex, sceneAsset.name);
}
```
