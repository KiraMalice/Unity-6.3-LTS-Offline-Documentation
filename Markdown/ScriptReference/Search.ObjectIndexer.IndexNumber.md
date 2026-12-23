---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ObjectIndexer.IndexNumber.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ObjectIndexer.IndexNumber.html"
source_sha256: 39b68e87121096f03544049dae5026149d47022c842ac1d785e78029de8aa14c
---

# [ObjectIndexer](Search.ObjectIndexer.md).IndexNumber

## Declaration

```csharp
public void IndexNumber(int documentIndex,
string name,
double number);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentIndex | Document where the indexed value was found. |
| name | Key used to retrieve the value. |
| number | Number value to store in the index. |

### Description

Adds a key-number value pair to the index. The key won't be added with variations.

The following example uses `IndexNumber` to index a number `testsize` property that can be searched using common number operators such as `>=`, i.e. `testsize>=4.2`.

```csharp
[CustomObjectIndexer(typeof(Collider), version = 3)]
static void IndexObjectSize(CustomObjectIndexerTarget target, ObjectIndexer indexer)
{
    var collider = target.target as Collider;
    if (collider == null)
        return;

    var totalSize = CustomSelectors.ComputeColliderSize(collider);
    indexer.IndexNumber(target.documentIndex, "collidersize", totalSize);
}
```
