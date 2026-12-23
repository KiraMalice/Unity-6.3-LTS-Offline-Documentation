---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.InvalidateMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.InvalidateMask.html"
source_sha256: 596a7381403909500324a9c6caf7eaebdc13a1d3f6f6981780ee48114f7bd716
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).InvalidateMask

## Declaration

```csharp
public void InvalidateMask(ulong documentKeyMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentKeyMask | A document key mask. |

### Description

Invalidate all properties stored from multiple documents that match a document key mask.

This operation is slower than the simpler [IPropertyDatabaseView.Invalidate](Search.IPropertyDatabaseView.Invalidate.md) since we cannot rely on a binary search to find all keys that match the mask.

```csharp
using (var view = propertyDatabase.GetView())
{
    // Store properties of multiple documents.
    for (ulong i = 0; i < 10; ++i)
    {
        for (var j = 0; j < 10; ++j)
            view.Store(i, view.CreatePropertyHash($"prop{j}"), $"value{j}");
    }

    // Invalidate all documents that match any set bits of the mask.
    ulong invalidatedDocumentMask = 2;
    view.InvalidateMask(invalidatedDocumentMask);

    // The invalidated documents can no longer be retrieved.
    for (ulong i = 0; i < 10; ++i)
    {
        if ((i & invalidatedDocumentMask) == 0)
            continue;
        if (view.TryLoad(i, out IEnumerable<object> invalidatedDocumentValues))
            Assert.Fail("TryLoad should have failed to retrieve the invalidated document values.");
    }
}
```

Additional resources: [IPropertyDatabaseView.CreateDocumentKey](Search.IPropertyDatabaseView.CreateDocumentKey.md).
